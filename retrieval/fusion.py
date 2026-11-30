from langchain_core.documents import Document


def reciprocal_rank_fusion(vector_results : list[tuple[Document, float]], bm25_results: list[tuple[Document, float]], top_k: int = 5):
    rrf_scores = {}
    documents_map = {}
    vector_results.sort(key=lambda x: x[1])
    bm25_results.sort(key=lambda x: x[1], reverse=True)

    for index, (doc, score) in enumerate(vector_results):
        doc_id = (
            doc.metadata.get("source"),
            doc.metadata.get("page"),
            doc.page_content
        )

        rrf_scores[doc_id] = 1/(index+1+60)
        documents_map[doc_id] = doc

    for index, (doc, score) in enumerate(bm25_results):
        doc_id = (
            doc.metadata.get("source"),
            doc.metadata.get("page"),
            doc.page_content
        )
        if doc_id in rrf_scores:
            rrf_scores[doc_id] += 1/(index+1+60)
        else:
            rrf_scores[doc_id] = 1/(index+1+60)
            documents_map[doc_id] = doc

    results = []
    for doc_id, doc in documents_map.items():
        if doc_id in rrf_scores:
            results.append((doc, rrf_scores[doc_id]))

    results = sorted(results, key=lambda x: x[1], reverse=True)

    return results[:top_k]

