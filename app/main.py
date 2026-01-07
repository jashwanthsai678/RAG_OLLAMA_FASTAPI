from fastapi import FastAPI
from app.api import upload, query

app = FastAPI(
    title = "RAG API using LangChain + Ollama",
    description = "An API for Retrieval-Augmented Generation (RAG) using LangChain and Ollama.",
    version="1.0.0"
)

app.include_router(upload.router, prefix="/api")
app.include_router(query.router, prefix="/api")

@app.get("/")
def health_check():
    return {"status": "API is running"}

