from langchain_community.document_loaders import TextLoader

loader = TextLoader("company_policy.txt", encoding="utf-8")

documents = loader.load()

print(type(documents))
print(len(documents))

print(documents[0].page_content)
print(documents[0].metadata)