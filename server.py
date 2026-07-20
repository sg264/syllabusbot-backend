"""
FastAPI server for the AI Course Assistant
Wraps ask_bot.py functionality and provides REST endpoints for the frontend
"""

import os
import sys
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional
import logging
from pathlib import Path
from typing import List
import shutil
import chromadb
import subprocess

from dotenv import load_dotenv
load_dotenv()

# Import functions from ask_bot.py
sys.path.insert(0, os.path.dirname(__file__))
from ask_bot import retrieve, ask_llm, embed_query, client, collection

# ============================================================
# Logging Configuration
# ============================================================
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

from pathlib import Path

UPLOAD_FOLDER = Path(__file__).parent / "CourseMaterials"
UPLOAD_FOLDER.mkdir(exist_ok=True)



# ============================================================
# FastAPI App Setup
# ============================================================
app = FastAPI(
    title="SyllabusBot API",
    description="AI-powered syllabus and course material assistant",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# Pydantic Models
# ============================================================
class ChatRequest(BaseModel):
    """Request model for chat endpoint"""
    question: str
    top_k: Optional[int] = 4


class ChatResponse(BaseModel):
    """Response model for chat endpoint"""
    answer: str
    sources: list[str]
    status: str = "success"


class StatusResponse(BaseModel):
    """Response model for status endpoint"""
    status: str
    documents_indexed: int
    model: str
    embedding_model: str


class HealthResponse(BaseModel):
    """Response model for health check"""
    status: str
    database: str
    api: str


# ============================================================
# Health & Status Endpoints
# ============================================================
@app.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint
    Returns database and API status
    """
    try:
        # Check if ChromaDB is accessible
        db_status = "healthy"
        try:
            client = chromadb.PersistentClient(path="./course_kb")
            collection = client.get_or_create_collection("course_materials")

            collection.count()
        except Exception as e:
            logger.error(f"Database check failed: {e}")
            db_status = "unhealthy"
        
        return HealthResponse(
            status="healthy",
            database=db_status,
            api="healthy"
        )
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=500, detail="Health check failed")


@app.get("/status", response_model=StatusResponse)
async def get_status():
    try:
        client = chromadb.PersistentClient(path="./course_kb")
        collection = client.get_or_create_collection("course_materials")

        document_count = collection.count()

        print("Documents in Chroma:", document_count)

        return StatusResponse(
            status="ready",
            documents_indexed=document_count,
            model="meta/llama-3.1-8b-instruct",
            embedding_model="nvidia/nv-embedqa-e5-v5"
        )

    except Exception as e:
        logger.error(f"Status check failed: {e}")
        raise HTTPException(status_code=500, detail="Status check failed")


# ============================================================
# Chat Endpoint
# ============================================================
@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint
    Retrieves relevant context and generates an answer using the LLM
    
    Request body:
    {
        "question": "Your question here",
        "top_k": 4  # optional, number of chunks to retrieve
    }
    
    Returns:
    {
        "answer": "Generated answer",
        "sources": ["source1.pdf", "source2.docx"],
        "status": "success"
    }
    """
    if not request.question or not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    
    try:
        logger.info(f"Processing question: {request.question[:50]}...")
        
        # Retrieve relevant chunks from knowledge base
        chunks = retrieve(request.question, top_k=request.top_k)
        
        if not chunks:
            return ChatResponse(
                answer="I couldn't find any relevant information in the course materials about your question. Please try rephrasing or asking a more specific question.",
                sources=[],
                status="success"
            )
        
        # Generate answer using LLM
        answer = ask_llm(request.question, chunks)
        
        # Extract unique source filenames
        sources = list(set(chunk.get("filename", "unknown") for chunk in chunks))
        
        logger.info(f"Successfully generated answer for question")
        
        return ChatResponse(
            answer=answer,
            sources=sources,
            status="success"
        )
    
    except Exception as e:
        logger.error(f"Chat endpoint error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing question: {str(e)}")


# ============================================================
# Root Endpoint
# ============================================================
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "name": "SyllabusBot API",
        "version": "1.0.0",
        "endpoints": {
            "health": "GET /health",
            "status": "GET /status",
            "chat": "POST /chat"
        }
    }




# ============================================================
# Upload Endpoint
# ============================================================

# ============================================================
# Upload Endpoint
# ============================================================

@app.post("/upload")
async def upload_files(files: List[UploadFile] = File(...)):
    uploaded = []

    for file in files:
        extension = Path(file.filename).suffix.lower()

        if extension not in [".pdf", ".docx", ".pptx", ".txt", ".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif", ".webp"]:
            raise HTTPException(
                status_code=400,
                detail=f"{file.filename} is not a supported file type."
            )

        destination = UPLOAD_FOLDER / file.filename

        print(f"\nSaving uploaded file to: {destination.resolve()}")

        with open(destination, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        print("Saved:", destination.exists())

        uploaded.append(file.filename)

    print("\nRebuilding Knowledge Base...\n")

    try:
        subprocess.run(
        [sys.executable, "build.py"],
        cwd=Path(__file__).parent,
        check=True
    )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Knowledge base build failed:\n{e}"
        )

    return {
        "status": "success",
        "uploaded": uploaded
    }


# ============================================================
# Manual Build Endpoint
# ============================================================

@app.post("/build")
async def build_database():

    print("\nManual rebuild started...\n")

    try:
        subprocess.run(
    [sys.executable, "build.py"],
    cwd=Path(__file__).parent,
    check=True

        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Knowledge base build failed:\n{e}"
        )

    return {
        "status": "success",
        "message": "Knowledge base rebuilt successfully."
    }

# Mount static files for frontend (must come after API routes but before running the app)
app.mount("/", StaticFiles(directory="../frontend/dist", html=True), name="frontend")


# ============================================================
# Main
# ============================================================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )