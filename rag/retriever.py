
from rag.vector_store import load_vector_store


def retrieve_documents(question, k=3):
    vector_store = load_vector_store()

    documents = vector_store.similarity_search(
        question,
        k=k
    )

    # Avoid passing the same article more than once.
    unique_documents = []
    seen_articles = set()

    for document in documents:
        article_id = document.metadata.get(
            "article_id",
            document.page_content[:100]
        )

        if article_id not in seen_articles:
            seen_articles.add(article_id)
            unique_documents.append(document)

    return unique_documents
