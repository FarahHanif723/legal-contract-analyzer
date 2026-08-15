import chromadb
from sentence_transformers import SentenceTransformer
import json

embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection(name="risk_patterns")

# Map each contract type to its data file
CONTRACT_TYPE_FILES = {
    "freelance": "app/data/freelance_risk_patterns.json",
    "rent": "app/data/rent_risk_patterns.json",
    "nda": "app/data/nda_risk_patterns.json",
    "employment": "app/data/employment_risk_patterns.json",
}


def load_risk_patterns(json_path: str):
    """Load risk patterns from a given JSON file."""
    with open(json_path, "r", encoding="utf-8") as f:
        return json.load(f)


def build_vector_store_for_type(contract_type: str, json_path: str):
    """
    Convert each risk pattern (for one contract type) into an embedding
    and store it in ChromaDB, tagged with its contract_type.
    """
    patterns = load_risk_patterns(json_path)

    documents = []
    metadatas = []
    ids = []

    for pattern in patterns:
        documents.append(pattern["risky_version"]["pattern"])
        metadatas.append({
            "clause_type": pattern["clause_type"],
            "category": pattern["category"],
            "version": "risky",
            "risk_level": pattern["risky_version"]["risk_level"],
            "explanation": pattern["risky_version"]["why_risky"],
            "contract_type": contract_type
        })
        ids.append(f"{contract_type}_{pattern['id']}_risky")

        documents.append(pattern["fair_version"]["pattern"])
        metadatas.append({
            "clause_type": pattern["clause_type"],
            "category": pattern["category"],
            "version": "fair",
            "explanation": pattern["fair_version"]["why_fair"],
            "contract_type": contract_type
        })
        ids.append(f"{contract_type}_{pattern['id']}_fair")

    embeddings = embedding_model.encode(documents).tolist()

    collection.add(
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )

    print(f"Stored {len(documents)} entries for contract_type: {contract_type}")


def build_all_vector_stores():
    """Load and store risk patterns for every contract type."""
    for contract_type, json_path in CONTRACT_TYPE_FILES.items():
        build_vector_store_for_type(contract_type, json_path)
    print("\nAll contract types loaded into ChromaDB.")


if __name__ == "__main__":
    build_all_vector_stores()