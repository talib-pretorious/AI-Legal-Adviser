import os

from dotenv import load_dotenv
from crewai.tools import tool

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


@tool("Legal Provision Search Tool")
def search_legal_provisions(query: str) -> list[dict]:
    """
    Search the Bharatiya Nyaya Sanhita, 2023 vector database
    for potentially relevant legal provisions.

    Args:
        query (str): Natural-language description of the legal issue.

    Returns:
        list[dict]: Relevant BNS provisions with metadata and content.
    """

    load_dotenv()

    persist_dir = "./bns_vectordb"
    collection_name = "bns_sections"

    embedding_function = HuggingFaceEmbeddings()

    vector_db = Chroma(
        collection_name=collection_name,
        persist_directory=persist_dir,
        embedding_function=embedding_function
    )

    docs = vector_db.similarity_search(
        query,
        k=5
    )

    return [
        {
            "act": doc.metadata.get("act"),
            "section": doc.metadata.get("section"),
            "section_title": doc.metadata.get("section_title"),
            "chapter": doc.metadata.get("chapter"),
            "chapter_title": doc.metadata.get("chapter_title"),
            "content": doc.page_content,
            "source": doc.metadata.get("source")
        }
        for doc in docs
    ]


if __name__ == "__main__":

    results = search_legal_provisions.func(
        "Someone broke into my house and stole jewelry and cash"
    )

    for result in results:

        print("\n" + "=" * 70)
        print(result)