from langchain_core.output_parsers import JsonOutputParser
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
load_dotenv()
MODEL ="openai/gpt-oss-20b"
llm=ChatGroq(model=MODEL,api_key=os.getenv("GROQ_API_KEY"))
prompt = ChatPromptTemplate.from_messages([
    ("system", "Return employee details in valid JSON only."),
    ("human", "{topic}")
])
parser=JsonOutputParser()

chain = prompt | llm | parser

response = chain.invoke({
    "topic": "Bharathi is a Python Developer. Her skills are Python, Django and DRF."
})
print(response)
print(response["name"])