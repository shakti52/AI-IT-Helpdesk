import shutil
from pathlib import Path

from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

from rag.document_processor import load_documents


PROJECT_DIR = Path(__file__).resolve().parent.parent
CHROMA_DIR = PROJECT_DIR / "chroma_db"

COLLECTION_NAME = "it_support"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def rebuild_vector_store():
    # Remove old chunks and stale embeddings.
    if CHROMA_DIR.exists():
        shutil.rmtree(CHROMA_DIR)

    documents = load_documents()

    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_DIR)
    )

    print("ChromaDB rebuilt successfully.")
    print(f"Complete articles indexed: {len(documents)}")

    return vector_store


def load_vector_store():
    if not CHROMA_DIR.exists():
        raise FileNotFoundError(
            "ChromaDB does not exist. Rebuild the vector store first."
        )

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR)
    )


def create_vector_store():
    return rebuild_vector_store()
