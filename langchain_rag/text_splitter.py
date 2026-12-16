
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader

# Step 1: Load document
loader = TextLoader("company_policy.txt", encoding="utf-8")
documents = loader.load()

# Step 2: Create text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=30
)

# Step 3: Split document
chunks = text_splitter.split_documents(documents)

# Step 4: Print results
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print(chunk.page_content)
    print(chunk.metadata)
