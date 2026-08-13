from pydantic import BaseModel
from typing import List


class ClauseAnalysis(BaseModel):
    clause_title: str
    clause_text: str
    risk_level: str
    verdict: str
    explanation: str


class AnalyzeResponse(BaseModel):
    filename: str
    contract_type: str
    total_clauses: int
    results: List[ClauseAnalysis]