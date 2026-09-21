import json

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document


# --------------------------------------------------
# 1. Load BNS JSON
# --------------------------------------------------

with open("bns.json", "r", encoding="utf-8") as file:
    bns_data = json.load(file)


# --------------------------------------------------
# 2. Convert sections into LangChain Documents
# --------------------------------------------------

documents = []

for item in bns_data:

    document = Document(
        page_content=item["content"],

        metadata={
            "section": item["section"],
            "section_title": item["section_title"],
            "chapter": item["chapter"],
            "chapter_title": item["chapter_title"],
            "act": item["act"],
            "source": item["source"]
        }
    )

    documents.append(document)


# --------------------------------------------------
# 3. Create Embedding Model
# --------------------------------------------------

embedding_function = HuggingFaceEmbeddings()


# --------------------------------------------------
# 4. Create BNS Vector Database
# --------------------------------------------------

vector_db = Chroma.from_documents(
    documents=documents,

    embedding=embedding_function,

    collection_name="bns_sections",

    persist_directory="./bns_vectordb"
)


# --------------------------------------------------
# 5. Confirmation
# --------------------------------------------------

print("=" * 60)
print("BNS VECTOR DATABASE CREATED SUCCESSFULLY")
print("=" * 60)

print(f"Total sections added: {len(documents)}")
print("Collection: bns_sections")
print("Database: ./bns_vectordb")