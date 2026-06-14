from pydantic import BaseModel
from typing import List, Optional

class QuestionRequest(BaseModel):
    question: str

class Source(BaseModel):
    title: str
    tag: Optional[str] = None
    question_score: Optional[int] = None
    answer_score: Optional[int] = None
    snippet: str

class QuestionResponse(BaseModel):
    question: str
    answer: str
    sources: List[Source]