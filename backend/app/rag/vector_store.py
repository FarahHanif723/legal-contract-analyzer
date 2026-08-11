import chromadb
from sentence_transformers import SentenceTransformer
import json

# Load the embedding model , this converts text into numbers (vectors)
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# Setup ChromaDB , saves data locally in a folder called chroma_db
chroma_client = chromadb.PersistentClient(path="./chroma_db")

# Create (or get existing) collection where we store all risk patterns
collection = chroma_client.get_or_create_collection(name="risk_patterns")


def load_risk_patterns(json_path: str = "app/data/freelance_risk_patterns.json"):
    """Load the risk patterns from our JSON knowledge base file."""
    with open(json_path, "r", encoding="utf-8") as f: # Use UTF-8 encoding to correctly read text, including special characters
        patterns = json.load(f) # Load the JSON data and convert it into a Python object
    return patterns


def build_vector_store():
    """
    Convert each risk pattern into an embedding and store it in ChromaDB.
    Each entry gets a 'contract_type' label so that later, when we add
    more contract types (rent, NDA, etc), we can filter correctly.
    """
    patterns = load_risk_patterns()
    contract_type = "freelance"  # this file currently only has freelance patterns

    documents = []
    metadatas = []
    ids = []

    for pattern in patterns:
        # Store the RISKY version as one entry
        documents.append(pattern["risky_version"]["pattern"])
        metadatas.append({
            "clause_type": pattern["clause_type"],
            "category": pattern["category"],
            "version": "risky",
            "risk_level": pattern["risky_version"]["risk_level"],
            "explanation": pattern["risky_version"]["why_risky"],
            "contract_type": contract_type
        })
        ids.append(pattern["id"] + "_risky")

        # Store the FAIR version as a separate entry
        documents.append(pattern["fair_version"]["pattern"])
        metadatas.append({
            "clause_type": pattern["clause_type"],
            "category": pattern["category"],
            "version": "fair",
            "explanation": pattern["fair_version"]["why_fair"],
            "contract_type": contract_type
        })
        ids.append(pattern["id"] + "_fair")

    # Convert all documents into embeddings at once
    embeddings = embedding_model.encode(documents).tolist()

    # Save everything into ChromaDB
    collection.add(
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )

    print(f"Stored {len(documents)} pattern entries in ChromaDB (contract_type: {contract_type}).")


if __name__ == "__main__":
    build_vector_store()