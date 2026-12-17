from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os
from dotenv import load_dotenv
import os

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

vectorstore = Chroma(
    collection_name="company_policy",
    embedding_function=embeddings,
    persist_directory="./langchain_chroma_db"
)

retriever = vectorstore.as_retriever(
    search_kwargs={"k": 2}
)

results = retriever.invoke(
    "How many annual leave days are provided?"
)

for doc in results:
    print("Content:", doc.page_content)
    print("Metadata:", doc.metadata)
    print("----------------")

print("Total stored documents:", vectorstore._collection.count())