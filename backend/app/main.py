from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.api.routes import router
import os
import chromadb

app = FastAPI(title="Legal Contract Analyzer API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.on_event("startup")
def build_vector_store_if_needed():
    """
    On server startup, check if ChromaDB already has data.
    If it's empty (e.g. fresh deployment with no chroma_db folder),
    automatically build it from the risk pattern JSON files.
    """
    chroma_client = chromadb.PersistentClient(path="./chroma_db")
    collection = chroma_client.get_or_create_collection(name="risk_patterns")

    if collection.count() == 0:
        print("ChromaDB is empty. Building vector store from risk patterns...")
        from app.rag.vector_store import build_all_vector_stores
        build_all_vector_stores()
        print("Vector store build complete.")
    else:
        print(f"ChromaDB already has {collection.count()} entries. Skipping build.")


static_dir = os.path.join(os.path.dirname(__file__), "..", "static")
if os.path.exists(static_dir):
    app.mount("/", StaticFiles(directory=static_dir, html=True), name="static")
else:
    @app.get("/")
    def root():
        return {"message": "Legal Contract Analyzer API is running"}