from rank_bm25 import BM25Okapi
from langchain_core.documents import Document


def tokenize(text: str):
    return text.lower().split()


def build_bm25_index(documents: list[Document]):
    tokenized_documents = []
    for doc in documents:
        tokenized_documents.append(tokenize(doc.page_content))

    return BM25Okapi(tokenized_documents)


def bm25_search(
        bm25_index: BM25Okapi,
        documents: list[Document],
        query: str,
        top_k: int = 5
):
    tokenized_query = tokenize(query)
    # n_documents = bm25_index.get_top_n(tokenized_query, documents, n=top_k)
    scores = bm25_index.get_scores(tokenized_query)
    results = list(zip(documents, scores))
    results.sort(key=lambda x: x[1], reverse=True)
    return  results[:top_k]

