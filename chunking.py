text = """
Python is a popular programming language.
It is widely used in artificial intelligence.
Django is a Python web framework.
ChromaDB stores and searches vector embeddings.
Gemini can generate text embeddings.
"""
def chunk_text(text):
    chunks=[]
    words=text.split()
    for i in range(0,len(words),3):
        chunk=" ".join(words[i:i+3])
        chunks.append(chunk)
    return chunks



chunk_result=chunk_text(text)
print(chunk_result)