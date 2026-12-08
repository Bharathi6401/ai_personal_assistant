import os
import chromadb
from dotenv import load_dotenv
from google import genai

load_dotenv()

gemini_client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

chroma_client = chromadb.Client()

MODEL = "gemini-embedding-001"

collection = chroma_client.create_collection(
    name="my_documents",
    metadata={"hnsw:space": "cosine"}
)
documents = [
    "I love Python programming",
    "I enjoy learning coding",
    "The weather is sunny today",
    "Python is useful for AI development"
]

document_embeddings = []

for document in documents:
    response = gemini_client.models.embed_content(
        model=MODEL,
        contents=document
    )

    document_embeddings.append(
        response.embeddings[0].values
    )

collection.add(
    ids=["doc1", "doc2", "doc3", "doc4"],
    documents=documents,
    embeddings=document_embeddings
)

print("Documents stored successfully!")


query = "I enjoy coding"

response = gemini_client.models.embed_content(
    model=MODEL,
    contents=query
)

query_embedding = response.embeddings[0].values

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

print("\nRetrieved Documents:")
print(results["documents"])

print("\nDistances:")
print(results["distances"])