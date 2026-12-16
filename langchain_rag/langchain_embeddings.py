from langchain_google_genai import GoogleGenerativeAIEmbeddings
import os
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader

load_dotenv()
loader=TextLoader("company_policy.txt",encoding="utf-8")
documents=loader.load()
text_splitter=RecursiveCharacterTextSplitter(chunk_size=200,chunk_overlap=30)
chunks=text_splitter.split_documents(documents)



MODEL="gemini-embedding-001"
embeddings = GoogleGenerativeAIEmbeddings(
    model=MODEL,
    google_api_key=os.getenv("GEMINI_API_KEY")
)
texts=[chunk.page_content for chunk in chunks]
vector = embeddings.embed_documents(texts)

# Step 4: Print results
print("Total chunks:", len(chunks))

print("Total embeddings:",len(vector))
print("Dimension of the first vector:",len(vector[0]))

