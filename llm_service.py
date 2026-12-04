import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client=OpenAI(api_key=os.getenv("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1")

MODEL="openai/gpt-oss-20b"

def get_llm_response(messages):
    try:
        response=client.chat.completions.create(model=MODEL,messages=messages)
        result=response.choices[0].message.content
        return result
    except Exception as e:
        print(f"API Error:",{e})
        return None