
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.rag_chain import get_rag_chain

router = APIRouter()

class QueryRequest(BaseModel):
    question: str

@router.post("query")
def query_documents():
    qa_chain = get_rag_chain()
    
    if qa_chain is None:
        raise HTTPException(
            status_code=400,
            detail="No documents uploaded yet"
        )
    response = qa_chain(request.question)
    
    return {
        "question" : request.question,
        "answer" : response["result"],
    }
