import os
from typing import List
import chromadb
from chromadb.config import Settings


CHROMA_DIR = os.getenv("CHROMA_PERSIST_DIRECTORY", "./chroma_data")


def get_chroma_client():
    # Local Chroma client using persistent directory
    client = chromadb.Client(Settings(chroma_db_impl="duckdb+parquet", persist_directory=CHROMA_DIR))
    return client


def upsert_documents(collection_name: str, docs: List[str], metadatas=None, ids=None):
    client = get_chroma_client()
    coll = client.get_or_create_collection(name=collection_name)
    coll.add(documents=docs, metadatas=metadatas, ids=ids)
    client.persist()


def query_collection(collection_name: str, query: str, n_results: int = 4):
    client = get_chroma_client()
    coll = client.get_or_create_collection(name=collection_name)
    results = coll.query(query_texts=[query], n_results=n_results)
    return results
