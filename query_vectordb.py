import os

from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


load_dotenv()

# Get ChromaDB path from .env
persist_directory_path = os.getenv("PERSIST_DIRECTORY_PATH")

if not persist_directory_path:
    raise EnvironmentError(
        "PERSIST_DIRECTORY_PATH is not set in .env"
    )


query = "What is the IPC section for Theft?"

db = Chroma(
    collection_name="ipc_collection",
    persist_directory=persist_directory_path,
    embedding_function=HuggingFaceEmbeddings()
)

docs = db.similarity_search(query, k=3)


result = []

for doc in docs:
    result.append({
        "section": doc.metadata.get("section"),
        "section_title": doc.metadata.get("section_title"),
        "chapter": doc.metadata.get("chapter"),
        "chapter_title": doc.metadata.get("chapter_title"),
        "content": doc.page_content
    })

print(result)