from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os
import sys

# Add core and rag folders to Python's path so we can import from them
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(current_dir, "..", "core"))
sys.path.append(os.path.join(current_dir, "..", "rag"))

from document_parser import extract_text
from clause_splitter import split_into_clauses
from risk_analyzer import analyze_contract

router = APIRouter()

UPLOAD_DIR = "temp_uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/analyze")
async def analyze_document(file: UploadFile = File(...), contract_type: str = "freelance"):
    """
    Accepts a contract file (PDF or DOCX), extracts text, splits into clauses,
    and analyzes each clause for risk using the RAG pipeline.
    """
    # Validate file type
    allowed_extensions = [".pdf", ".docx"]
    file_ext = os.path.splitext(file.filename)[1].lower()
    if file_ext not in allowed_extensions:
        raise HTTPException(status_code=400, detail="Only PDF and DOCX files are supported.")

    # Save the uploaded file temporarily
    temp_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        # Run the pipeline
        text = extract_text(temp_path)
        clauses = split_into_clauses(text)
        results = analyze_contract(clauses, contract_type=contract_type)

        return {
            "filename": file.filename,
            "contract_type": contract_type,
            "total_clauses": len(results),
            "results": results
        }
    finally:
        # Clean up the temp file regardless of success or failure
        if os.path.exists(temp_path):
            os.remove(temp_path)