from langchain_groq import ChatGroq
import os
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv

load_dotenv()

# client=OpenAI(api_key=os.getenv("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1",max_retries=0)

MODEL="openai/gpt-oss-20b"
llm=ChatGroq(model=MODEL,temperature=0.7,max_retries=0,api_key=os.getenv("GROQ_API_KEY"))

messages=[SystemMessage(content="You are a concise Python assistant."),
          HumanMessage("How to build rag pipeline?")]

response=llm.invoke(messages)
print(response.content)