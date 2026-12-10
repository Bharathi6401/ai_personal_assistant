# retrieve_chunks.py

import chromadb
from embedding_chunks import generate_embedding

# Initialize ChromaDB
chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = chroma_client.get_collection(
    name="company_docs"
)


def retrieve_chunks(query, source=None, n_results=3):

    # Generate query embedding
    response = generate_embedding([query])
    query_embeddings = response[0]

    # Prepare query arguments
    query_args = {
        "query_embeddings": [query_embeddings],
        "n_results": n_results
    }

    # Apply metadata filter when provided
    if source:
        query_args["where"] = {"source": source}

    # Retrieve relevant chunks
    results = collection.query(**query_args)

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    return documents, metadatas


# Test retrieval
if __name__ == "__main__":

    query = "How does Django ORM work?"

    documents, metadatas = retrieve_chunks(
        query,
        source="django_notes.pdf"
    )

    print("Retrieved Documents:")
    print(documents)

    print("\nSource Metadata:")
    print(metadatas)
# import chromadb
# from embedding_chunks import generate_embedding

# chroma_client = chromadb.PersistentClient(
#     path="./chroma_db"
# )

# collection = chroma_client.get_collection(
#     name="company_docs"
# )

# query = "What is Django?"
# response=generate_embedding([query])
# query_embeddings=response[0]
# where={"source": "python_notes.pdf"}
# results=collection.query(query_embeddings=[query_embeddings],n_results=3,where=where)
# print(len(query_embeddings))
# print(results["documents"])
# print(results["distances"])
# print(results["metadatas"])

# query = "How do I build REST APIs?"

# response = generate_embedding([query])
# query_embeddings = response[0]

# results = collection.query(
#     query_embeddings=[query_embeddings],
#     n_results=3,
#     where={"source": "django_notes.pdf"}
# )

# print(results["documents"])
# print(results["metadatas"])
# print(results["distances"])