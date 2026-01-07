import os
from typing import List
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OllamaEmbeddings
from app.core.config import VECTORSTORE_DIR

def split_documents(documents: List[Document]) -> List[Document]:
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = text_splitter.split_documents(documents)
    return chunks

def get_embedding_model():
    return OllamaEmbeddings(model="nomic-embed-text")

def create_vectorstore(chunks):
    embeddings = get_embedding_model()
    
    vectorstore = FAISS.from_documents(
        document = chunks,
        embedding = embeddings
    )
    
    vectorstore.save_local(VECTORSTORE_DIR)
    return vectorstore 
    
def load_vectorstore():
    embeddings = get_embedding_model()
    
    if not os.path.exist(VECTORSTORE_DIR):
        return None
    
    return FAISS.load_local(VECTORSTORE_DIR, embeddings, allow_dangerous_deserialization=True)

