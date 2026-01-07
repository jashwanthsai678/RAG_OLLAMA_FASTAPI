from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.prompts import ChatPromptTemplate

from app.services.vectorstore import load_vectorstore

def get_llm():
    return Ollama(
        model="llama3",
        temperature=0
    )


def get_rag_chain():
    vectorstore = load_vectorstore()

    if vectorstore is None:
        return None

    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4}
    )

    llm = get_llm()

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=False
    )

    return qa_chain
