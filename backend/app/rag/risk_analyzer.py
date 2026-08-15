import os
import json
from groq import Groq
from dotenv import load_dotenv
import chromadb
from sentence_transformers import SentenceTransformer

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_collection(name="risk_patterns")


def retrieve_similar_pattern(clause_text: str, contract_type: str = "freelance", n_results: int = 2):
    """
    Given a clause's text, find the most similar risk patterns from ChromaDB.
    Filters by contract_type so only relevant patterns are considered.
    """
    query_embedding = embedding_model.encode([clause_text]).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=n_results,
        where={"contract_type": contract_type}
    )

    matches = []
    for i in range(len(results["documents"][0])):
        matches.append({
            "matched_pattern_text": results["documents"][0][i],
            "metadata": results["metadatas"][0][i],
            "distance": results["distances"][0][i]
        })

    return matches

# Jo similar patterns mil gaye hain, unko LLM ko dekar actual user ke clause ka final decision karwana.
def analyze_clause(clause_title: str, clause_text: str, contract_type: str = "freelance"):
    """
    Analyzes a single clause: retrieves similar known patterns, then asks the LLM
    to judge whether this specific clause is risky or fair, using those patterns as context.
    """
    similar_patterns = retrieve_similar_pattern(clause_text, contract_type)

    # Build context text from the retrieved patterns
    context_text = ""
    for match in similar_patterns:
        meta = match["metadata"]
        context_text += f"- [{meta['version'].upper()}] {meta['clause_type']}: {match['matched_pattern_text']} (Why: {meta['explanation']})\n"

    prompt = f"""You are a contract risk analysis assistant. Analyze the following clause 
from a freelance contract. Use the reference patterns below (retrieved from a knowledge base) 
to help you judge whether this clause is risky or fair for the freelancer.

Clause Title: {clause_title}
Clause Text: {clause_text}

Reference patterns (for context, may or may not directly apply):
{context_text}

Respond ONLY with a valid JSON object, no other text, in this exact format:
{{
    "risk_level": "high" or "medium" or "low" or "none",
    "verdict": "risky" or "fair" or "neutral",
    "explanation": "a plain-language explanation of why, in 1-2 sentences"
}}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    raw_output = response.choices[0].message.content.strip()
    if raw_output.startswith("```"):
        raw_output = raw_output.strip("`")
        raw_output = raw_output.replace("json", "", 1).strip()

    result = json.loads(raw_output)
    result["clause_title"] = clause_title
    result["clause_text"] = clause_text

    return result


def analyze_contract(clauses: list, contract_type: str = "freelance"):
    """
    Takes a list of clauses (from clause_splitter) and analyzes each one.
    Returns a list of analysis results.
    """
    results = []
    for clause in clauses:
        analysis = analyze_clause(clause["clause_title"], clause["clause_text"], contract_type)
        results.append(analysis)
        print(f"Analyzed: {clause['clause_title']} -> {analysis['verdict']} ({analysis['risk_level']})")
    return results


if __name__ == "__main__":
    import sys
    import os

    # Get the absolute path to the 'core' folder and add it to Python's search path
    current_dir = os.path.dirname(os.path.abspath(__file__))
    core_dir = os.path.join(current_dir, "..", "core")
    sys.path.append(core_dir)

    from document_parser import extract_text
    from clause_splitter import split_into_clauses

    # Path to the test contract (adjust if needed)
    contract_path = os.path.join(current_dir, "..", "..", "..", "test_contract.pdf")

    text = extract_text(contract_path)
    clauses = split_into_clauses(text)
    results = analyze_contract(clauses)

    print("\n\nFull results:")
    print(json.dumps(results, indent=2))