from langchain_core.prompts import ChatMessagePromptTemplate
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()

MODEL="openal/gpt-oss-20s"
llm=