import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def split_into_clauses(contract_text: str) -> list:
    """
    Uses the LLM to split a contract's full text into individual clauses.
    Returns a list of dicts: [{"clause_title": ..., "clause_text": ...}, ...]
    """

    prompt = f"""You are a contract analysis assistant. Split the following contract 
into its individual clauses or sections.

Return ONLY a valid JSON array, with no other text before or after it. 
Each item in the array must be an object with exactly two keys:
- "clause_title": a short title for the clause (e.g. "Payment Terms")
- "clause_text": the full text of that clause

Contract text:
\"\"\"
{contract_text}
\"\"\"

Return only the JSON array, nothing else.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    raw_output = response.choices[0].message.content.strip()

    # Sometimes the model wraps output in ```json ... ``` - remove that if present
    if raw_output.startswith("```"):
        raw_output = raw_output.strip("`")
        raw_output = raw_output.replace("json", "", 1).strip()

    clauses = json.loads(raw_output)
    return clauses


# This block only runs when this file is executed directly (for testing)
if __name__ == "__main__":
    from document_parser import extract_text

    sample_text = extract_text("test_contract.pdf")
    result = split_into_clauses(sample_text)

    print(f"Found {len(result)} clauses:\n")
    for i, clause in enumerate(result, 1):
        print(f"{i}. {clause['clause_title']}")
        print(f"   {clause['clause_text'][:100]}...")
        print()