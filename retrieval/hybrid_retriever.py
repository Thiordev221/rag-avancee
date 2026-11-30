from langchain_chroma import Chroma
from langchain_core.documents import Document
from rank_bm25 import BM25Okapi
from embedding_retriever import vector_search
from bm25_retriever import bm25_search
from retrieval.fusion import reciprocal_rank_fusion


def hybrid_search(vector_db: Chroma, bm25_index: BM25Okapi, documents: list[Document], query: str, top_k: int = 3):
    vector_results = vector_search(vector_db, query, top_k=top_k)
    bm25_results = bm25_search(bm25_index, documents, query, top_k=top_k)
    return reciprocal_rank_fusion(vector_results, bm25_results, top_k=top_k)
