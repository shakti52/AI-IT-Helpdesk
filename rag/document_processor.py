
import re
from pathlib import Path

from langchain_core.documents import Document


PROJECT_DIR = Path(__file__).resolve().parent.parent
KB_FILE = PROJECT_DIR / "knowledge_base" / "it_support.txt"


def load_documents():
    if not KB_FILE.exists():
        raise FileNotFoundError(
            f"Knowledge base file not found: {KB_FILE}"
        )

    text = KB_FILE.read_text(encoding="utf-8").strip()

    if not text:
        raise ValueError("The knowledge base file is empty.")

    # Each KB article becomes one complete document.
    articles = re.findall(
        r"(?ms)^KB-\d+:.*?(?=^KB-\d+:|\Z)",
        text
    )

    documents = []

    # If the file does not use KB-XX headings,
    # treat the entire file as one document.
    if not articles:
        articles = [text]

    for article in articles:
        article = article.strip()

        if not article:
            continue

        article_id_match = re.search(
            r"^KB-\d+",
            article,
            re.MULTILINE
        )

        article_id = (
            article_id_match.group(0)
            if article_id_match
            else "GENERAL-KB"
        )

        title_match = re.search(
            r"^KB-\d+:\s*(.+)$",
            article,
            re.MULTILINE
        )

        title = (
            title_match.group(1).strip()
            if title_match
            else "IT Support Knowledge"
        )

        documents.append(
            Document(
                page_content=article,
                metadata={
                    "article_id": article_id,
                    "title": title,
                    "source": "it_support.txt"
                }
            )
        )

    if not documents:
        raise ValueError(
            "No knowledge base articles could be loaded."
        )

    print(f"Loaded {len(documents)} complete KB articles.")

    return documents
