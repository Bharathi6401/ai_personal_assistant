import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()

MODEL="openai/gpt-oss-20b"
llm=ChatGroq(model=MODEL,api_key=os.getenv("GROQ_API_KEY"))

prompt=ChatPromptTemplate.from_messages([("system","you are {role}.Give answer only IN JSON format"),("human","explain {topic}")])
chain=prompt | llm

response= chain.invoke({
    "role":"Employee details give as JSON format",
    "topic": "Bharathi is a Python Developer. Her skills are Python, Django and DRF."
})
result=json.loads(response.content)
print(result)


# json_text = '{"name": "Bharathi", "age": 24}'

# result = json.loads(json_text)

# print(result["name"])
# print(result["age"])