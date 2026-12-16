from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
import os
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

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
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0
)

prompt = ChatPromptTemplate.from_messages([
    ("system", """
    You are a company policy assistant.
    Answer only using the provided context.
    If the answer is not available in the context,
    say: I don't have enough information in the provided documents.

    Context:
    {context}
    """),
    ("human", "{question}")
])
chain = prompt | llm | StrOutputParser()
def format_docs(docs):
    return "\n\n".join(
        doc.page_content for doc in docs
    )

question = "What is the company's maternity leave policy?"

docs = retriever.invoke(question)

context = format_docs(docs)

response = chain.invoke({
    "context": context,
    "question": question
})

print("Answer:", response)

print("\nSources:")
for doc in docs:
    print(doc.metadata)