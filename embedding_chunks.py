import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL="gemini-embedding-001"

chunks = [
    "Python is a programming language",
    "Django is a web framework",
    "ChromaDB stores embeddings"
]

def generate_embedding(chunks):
    chunk_embeddings=[]
    for chunk in chunks:
        response=client.models.embed_content(model=MODEL, contents=chunk)
        embedding=response.embeddings[0].values
        chunk_embeddings.append(embedding)
    
    return chunk_embeddings

embeddings = generate_embedding(chunks)

# print(len(embeddings))
# print(len(embeddings[0]))