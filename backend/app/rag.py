import os
from typing import List
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.docstore.document import Document
from app.vectorstore import upsert_documents, query_collection
from dotenv import load_dotenv

load_dotenv()

EMBED_MODEL = "text-embedding-3-small"


def chunk_text(text: str, chunk_size: int = 1000, chunk_overlap: int = 200) -> List[str]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_text(text)


def process_upload(file_path: str, collection: str = "default") -> dict:
    # Very simple file reader — extend for PDFs/Excel
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            raw = f.read()
    except Exception:
        raw = ""

    chunks = chunk_text(raw)
    # Create embeddings — LangChain OpenAI wrapper
    embeddings = OpenAIEmbeddings()
    docs = [Document(page_content=c) for c in chunks]

    # Upsert into Chroma
    upsert_documents(collection_name=collection, docs=chunks)
    return {"collection": collection, "chunks": len(chunks)}


def retrieve_context(query: str, collection: str = "default", top_k: int = 4) -> List[str]:
    results = query_collection(collection_name=collection, query=query, n_results=top_k)
    # Chroma returns nested structure — extract documents
    docs = []
    if results and "documents" in results:
        docs = [d for d in results["documents"][0]]
    return docs


def answer_query(query: str, collection: str = "default") -> dict:
    # Retrieve relevant chunks then call LLM (left as integration point)
    context_chunks = retrieve_context(query, collection)
    prompt = "\n\n".join(context_chunks) + f"\n\nQuestion: {query}"
    # TODO: call OpenAI/Claude chat completion with prompt+context
    return {"answer": "[LLM response placeholder]", "sources": context_chunks}
