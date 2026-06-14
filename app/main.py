from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.schemas import QuestionRequest
from app.rag import ask

import logging
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Python StackOverflow RAG API",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

######################################################################################

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.post("/ask")
def ask_question(request: QuestionRequest):
    logger.info(f"Received question: {request.question}")
    return ask(request.question)

######################################################################################