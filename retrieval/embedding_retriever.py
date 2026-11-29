from langchain_chroma import Chroma


def vector_search(vector_db: Chroma, query: str, k: int = 3):
    return vector_db.similarity_search_with_score(query, k=k)
