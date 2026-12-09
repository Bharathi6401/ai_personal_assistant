text = """
Python is a popular programming language.
It is widely used in artificial intelligence.
Django is a Python web framework.
ChromaDB stores and searches vector embeddings.
Gemini can generate text embeddings.
"""

def chunk_text(text,chunk_size,overlap):
    if overlap >= chunk_size:
        raise ValueError("Overlap must be smaller than chunk size")
    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")
    
    if overlap < 0:
        raise ValueError("Overlap cannot be negative")
    
    step=chunk_size-overlap
    chunks=[]
    words=text.split()
    for i in range(0,len(words),step):
        chunk=" ".join(words[i:i+chunk_size])
        chunks.append(chunk)
    return chunks



chunk_result=chunk_text(text,chunk_size=3,overlap=1)
print(chunk_result)