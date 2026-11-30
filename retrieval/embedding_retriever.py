from langchain_chroma import Chroma


def vector_search(vector_db: Chroma, query: str, top_k: int = 5):
    return vector_db.similarity_search_with_score(query, k=top_k)
