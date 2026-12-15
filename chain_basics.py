from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()
MODEL="openai/gpt-oss-20b"
llm=ChatGroq(model=MODEL,api_key=os.getenv("GROQ_API_KEY"))


prompt=ChatPromptTemplate.from_messages([("system","you are {role}"),("human","explain {topic}")])

chain=prompt | llm

response= chain.invoke({
    "role":"Python developer",
    "topic": "Decoreators"
})
print(response.content)
    