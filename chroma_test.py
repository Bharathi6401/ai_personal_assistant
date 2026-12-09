import os
import chromadb
from dotenv import load_dotenv
from google import genai

load_dotenv()

gemini_client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)
# chroma_client = chromadb.Client()
chroma_client=chromadb.PersistentClient(path='./chroma_db')

MODEL = "gemini-embedding-001"
documents = [
    "I love Python programming",
    "I enjoy learning coding",
    "The weather is sunny today",
    "Python is useful for AI development"
]
def generate_embedding(text):
        response=gemini_client.models.embed_content(model=MODEL,contents=text)
        result=response.embeddings[0].values
        return result
    
# chroma_client.delete_collection(name="my_documents")
collection=chroma_client.get_or_create_collection(name="my_documents", metadata={"hnsw:space":"cosine"})
def add_documents(documents):
    document_embeddings=[]
    for document in documents:
        document_embeddings.append(generate_embedding(document))
    ids = [f"doc{i}" for i in range(len(documents))]
    collection.upsert(ids=ids,documents=documents,embeddings=document_embeddings)


def search_documents(query,top_k=3):
    query_embedding=generate_embedding(query)
    results=collection.query(query_embeddings=[query_embedding],n_results=top_k)
    return results

def keyword_search(query,documents):
     results=[]
     for document in documents:
          if query.lower() in document.lower():
               results.append(document)
     return results

query = "I enjoy coding"
print(keyword_search(query, documents))
print("Documents added successfully!")
add_doc=add_documents(documents)
results = search_documents( "I want to build AI applications")
print("Retrieved Documents:")
for document, distance in zip(
    results["documents"][0],
    results["distances"][0]
):
    print("Document:", document)
    print("Distance:", distance)
    print()
print("Total documents:", collection.count())

# collection = chroma_client.get_or_create_collection(
#     name="my_documents",
#     metadata={"hnsw:space": "cosine"}
# )
# documents = [
#     "I love Python programming",
#     "I enjoy learning coding",
#     "The weather is sunny today",
#     "Python is useful for AI development"
# ]

# document_embeddings = []

# for document in documents:
#     response = gemini_client.models.embed_content(
#         model=MODEL,
#         contents=document
#     )

#     document_embeddings.append(
#         response.embeddings[0].values
#     )

# # collection.add(
# #     ids=["doc1", "doc2", "doc3", "doc4"],
# #     documents=documents,
# #     embeddings=document_embeddings
# # )

# print("Documents stored successfully!")


# query = "I enjoy coding"

# response = gemini_client.models.embed_content(
#     model=MODEL,
#     contents=query
# )

# query_embedding = response.embeddings[0].values

# results = collection.query(
#     query_embeddings=[query_embedding],
#     n_results=3
# )

# print("\nRetrieved Documents:")
# print(results["documents"])

# print("\nDistances:")
# print(results["distances"])