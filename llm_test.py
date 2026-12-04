from llm_service import get_llm_response

messages=[{"role":"user","content":"Explain python in 2 senteces"}]

answer=get_llm_response(messages)
print(answer)