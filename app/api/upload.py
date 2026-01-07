from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import os

from app.core.config import UPLOAD_DIR
from app.utils.file_utils import is_allowed_file
from app.services.loader import load_documents
from app.services.vectorstore import split_documents, create_vectorstore

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    if not is_allowed_file(file.filename):
        raise HTTPException(status_code=400, detail="Unsupported file format")

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # RAG pipeline
    documents = load_documents(file_path)
    chunks = split_documents(documents)
    create_vectorstore(chunks)

    return {
        "message": "File uploaded and indexed successfully",
        "filename": file.filename,
        "chunks_created": len(chunks)
    }
