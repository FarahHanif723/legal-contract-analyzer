# Multi Contract Analyzer

An AI-powered legal contract analyzer that reads a contract, breaks it into clauses, and explains — in plain English — which clauses are risky and which are fair, before you sign.

Built to solve a real problem: freelancers and small businesses often sign contracts without noticing unfavorable terms buried in the fine print. This tool gives them a fast, understandable first-pass review.

## What it does

- Upload a contract (PDF or DOCX)
- Select the contract type: Freelance Agreement, Rent Agreement, NDA, or Employment Contract
- The system extracts the text, splits it into individual clauses, and analyzes each one
- Every clause is flagged as **risky**, **fair**, or **neutral**, with a plain-language explanation of why

## How it works

This is a Retrieval-Augmented Generation (RAG) system, not a fine-tuned model. It combines a curated legal-risk knowledge base with a large language model to produce grounded, explainable results.

```
Contract upload (PDF/DOCX)
        ↓
Text extraction (PyMuPDF / python-docx)
        ↓
LLM splits the contract into individual clauses (Groq / Llama 3.3)
        ↓
Each clause is embedded (Sentence-Transformers) and compared against
a knowledge base of known risky/fair patterns stored in ChromaDB
        ↓
Matched patterns are passed to the LLM as context
        ↓
LLM returns a risk level, verdict, and plain-English explanation per clause
        ↓
Results are displayed in the React frontend
```

## Tech stack

**Backend:** Python, FastAPI, ChromaDB, Sentence-Transformers, Groq API (Llama 3.3 70B), LangChain-style RAG pipeline (custom-built)

**Frontend:** React (Vite), custom CSS

**Deployment:** Docker, Hugging Face Spaces

## Supported contract types

- Freelance / Service Agreements
- Rent Agreements
- NDAs (Non-Disclosure Agreements)
- Employment Contracts

Each contract type has its own curated knowledge base of risky and fair clause patterns, tagged and stored separately in the vector database. Adding a new contract type only requires a new pattern file — no changes to the core pipeline.

## Project structure

```
legal-contract-analyzer/
├── backend/
│   ├── app/
│   │   ├── api/          # FastAPI routes
│   │   ├── core/         # Document parsing, clause splitting
│   │   ├── rag/          # Vector store + risk analysis (RAG logic)
│   │   ├── data/         # Risk pattern knowledge bases (per contract type)
│   │   └── models/       # Pydantic schemas
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/   # UploadBox, ResultsView, Header, etc.
│   │   └── api/          # Backend API calls
└── Dockerfile
```

## Running locally

**Backend:**
```bash
cd backend
uv venv
.venv\Scripts\Activate.ps1
uv pip install -r requirements.txt
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Add a `.env` file in `backend/` with your Groq API key:
```
GROQ_API_KEY=your_key_here
```

## Why RAG instead of a fine-tuned model

Fine-tuning requires large labeled datasets and retraining for every new contract type. This project uses RAG instead: a small, curated knowledge base of risk patterns is embedded and retrieved at query time, then passed to the LLM as context. This makes the system easy to extend (just add a new pattern file), keeps outputs grounded in a defined knowledge base rather than the model's raw judgment, and avoids the cost and complexity of training.

## Live Demo

[Add your Hugging Face Space link here]

## Author

Farah Hanif — [GitHub](https://github.com/FarahHanif723)
