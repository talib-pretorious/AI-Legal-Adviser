from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


# --------------------------------------------------
# 1. Embedding model
# --------------------------------------------------

embedding_function = HuggingFaceEmbeddings()


# --------------------------------------------------
# 2. Load BNS ChromaDB
# --------------------------------------------------

vector_db = Chroma(
    collection_name="bns_sections",
    persist_directory="./bns_vectordb",
    embedding_function=embedding_function
)


# --------------------------------------------------
# 3. Test query
# --------------------------------------------------

query = "Someone broke into my house and stole jewelry and cash"


docs = vector_db.similarity_search(
    query,
    k=5
)


# --------------------------------------------------
# 4. Display results
# --------------------------------------------------

print("\n" + "=" * 70)
print("BNS RETRIEVAL RESULTS")
print("=" * 70)

for i, doc in enumerate(docs, start=1):

    print(f"\nRESULT {i}")
    print("-" * 70)

    print("Section:", doc.metadata.get("section"))
    print("Title:", doc.metadata.get("section_title"))
    print("Chapter:", doc.metadata.get("chapter"))
    print("Chapter Title:", doc.metadata.get("chapter_title"))
    print("Act:", doc.metadata.get("act"))
    print("Source:", doc.metadata.get("source"))

    print("\nContent:")
    print(doc.page_content[:1000])