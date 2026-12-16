from langchain_chroma import Chroma

vectorstore = Chroma(
    collection_name="company_policy",
    persist_directory="./langchain_chroma_db"
)

vectorstore.delete_collection()

print("Collection deleted successfully")