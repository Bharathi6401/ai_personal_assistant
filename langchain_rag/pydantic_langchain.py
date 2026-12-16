from pydantic import BaseModel
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()

class Employee(BaseModel):
    name: str
    role: str
    skills: list[str]

MODEL = "openai/gpt-oss-20b"

llm = ChatGroq(
    model=MODEL,
    api_key=os.getenv("GROQ_API_KEY")
)
structured_llm=llm.with_structured_output(Employee)
prompt = ChatPromptTemplate.from_messages([
    ("system", "Return employee details in valid JSON only."),
    ("human", "{topic}")
])
chain = prompt | structured_llm
response = chain.invoke({
    "topic": "Bharathi is a Python Developer. Her skills are Python, Django and DRF."
})
print(response)
print(response.name)