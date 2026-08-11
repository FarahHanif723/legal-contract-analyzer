import pymupdf as fitz
from docx import Document
import os



def extract_text_from_pdf(file_path: str) -> str:
    """Extract all text from a PDF file."""
    text = ""
    pdf_document = fitz.open(file_path)
    for page in pdf_document:
        text += page.get_text()
    pdf_document.close()
    return text


def extract_text_from_docx(file_path: str) -> str:
    """Extract all text from a DOCX file."""
    document = Document(file_path)
    text = "\n".join([paragraph.text for paragraph in document.paragraphs])
    return text


def extract_text(file_path: str) -> str:
    """
    Detect file type and extract text accordingly.
    Raises ValueError for unsupported file types.
    """
    file_extension = os.path.splitext(file_path)[1].lower() #split in name and extension

    if file_extension == ".pdf":
        return extract_text_from_pdf(file_path)
    elif file_extension == ".docx":
        return extract_text_from_docx(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_extension}")


# For testing

# This block only runs when you execute "python document_parser.py" directly
# It will NOT run when another file (like routes.py) imports this file
if __name__ == "__main__":
    sample_file = "test_contract.pdf"
    result = extract_text(sample_file)
    print(result)