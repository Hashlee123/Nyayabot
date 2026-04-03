# app.py
# FastAPI backend for NyayaBot
# Run with: uvicorn app:app --host 0.0.0.0 --port 8000

from contextlib import asynccontextmanager
import asyncio
import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, field_validator
from rag_pipeline import ask_question, initialize_rag
import uvicorn

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting NyayaBot — loading RAG pipeline...")
    await asyncio.to_thread(initialize_rag)
    logger.info("NyayaBot API is ready!")
    yield
    logger.info("NyayaBot API shutting down.")


app = FastAPI(
    title="NyayaBot API",
    description="AI-powered Indian Legal Assistant API",
    version="1.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["POST", "GET"],
    allow_headers=["*"],
)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error. Please try again later."},
    )


class QuestionRequest(BaseModel):
    question: str

    @field_validator("question")
    @classmethod
    def question_must_not_be_blank(cls, v: str) -> str:
        v = v.strip()
        if not v:
            raise ValueError("Question cannot be empty or whitespace.")
        if len(v) > 500:
            raise ValueError("Question too long. Maximum 500 characters.")
        return v


class QuestionResponse(BaseModel):
    answer: str
    sources: list
    question: str
    cases: list = []


@app.get("/")
def home():
    """Health check endpoint."""
    return {
        "message": "NyayaBot API is running",
        "status": "healthy",
        "description": "Indian Legal Assistant powered by AI",
    }


@app.post("/ask", response_model=QuestionResponse)
async def ask_legal_question(request: QuestionRequest):
    """
    Main endpoint — takes a legal question and returns an answer.
    POST /ask  body: {"question": "What is the punishment for theft?"}
    """
    try:
        result = await asyncio.to_thread(ask_question, request.question)
    except Exception as exc:
        logger.error(f"RAG pipeline error: {exc}", exc_info=True)
        raise HTTPException(
            status_code=503,
            detail="Could not process your question. Please try again.",
        )

    return QuestionResponse(
        answer=result["answer"],
        sources=result["sources"],
        question=result["question"],
        cases=result.get("cases", []),
    )


@app.get("/laws")
def get_available_topics():
    """Returns list of legal topics NyayaBot can answer."""
    return {
        "topics": [
            "Theft and property crimes",
            "Cheating and fraud",
            "Harassment and assault",
            "Domestic violence",
            "Workplace rights",
            "Tenant and landlord disputes",
            "Cybercrime",
            "Road and traffic offences",
            "Right to Information",
            "Drug offences",
            "Murder and attempt to murder",
        ]
    }


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=False)