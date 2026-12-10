import chromadb
from embedding_chunks import generate_embedding

chroma_client=chromadb.PersistentClient(path="./chroma_db")
collection=chroma_client.get_or_create_collection(name="company_docs")

def store_chunks(chunks,source):
    embeddings=generate_embedding(chunks)
    ids = [
    f"{source}_{i}"
    for i in range(len(chunks))
]
    metadatas=[{"source":source,"chunk_index": i} for i in range(len(chunks))]
    collection.add(ids=ids,documents=chunks,embeddings=embeddings, metadatas=metadatas)

chunks = [
    "Python is a programming language",
    "Django is a Python web framework",
    "ChromaDB stores embeddings"
]

store_chunks(chunks, "python_notes.pdf")

print(collection.count())

results = collection.get(
    ids=["chunk_1"],
    include=["documents", "metadatas"]
)

print(results)
django_chunks = [
    "Django is a high-level Python web framework.",
    "Django REST Framework is used to build REST APIs.",
    "Django ORM helps interact with databases.",
    "Django includes authentication and authorization."
]

store_chunks(django_chunks, "django_notes.pdf")

print(collection.count())
# collection.delete(
#     ids=["chunk_0", "chunk_1", "chunk_2"]
# )

# print(collection.count())