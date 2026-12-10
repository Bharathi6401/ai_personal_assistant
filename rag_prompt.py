# rag_prompt.py

import os
from openai import OpenAI
from dotenv import load_dotenv
from retrieve_chunks import retrieve_chunks

# Load environment variables
load_dotenv()

# Groq configuration
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    max_retries=0
)

MODEL = "openai/gpt-oss-20b"


# Build RAG prompt
def build_rag_prompt(context, question):
    prompt = f"""
                You are a helpful document assistant.

    Answer the user's question using the relevant information
    from the provided context.

    You may explain the information in your own words,
    but do not add facts that are not supported by the context.

    If the context does not contain enough information
    to answer the question, say:
    "I don't have enough information in the provided documents."
        Context:
        {context}

        Question:
        {question}
        """
    return prompt


# Generate answer using Groq
def generate_rag_answer(prompt):
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content

if __name__ == "__main__":
    
    question = "How does Django ORM work?"

    # Retrieve documents and metadata
    documents, metadatas = retrieve_chunks(
        question,
        source="django_notes.pdf"
    )

    # Build context
    context = "\n".join(documents)

    # Generate answer
    prompt = build_rag_prompt(context, question)
    answer = generate_rag_answer(prompt)

    print("\nQuestion:", question)
    print("\nAnswer:", answer)

    print("\nSources:")
    for metadata in metadatas:
        print(
            f"Document: {metadata['source']}, "
            f"Chunk: {metadata['chunk_index']}"
        )
print("\nSources:")

unique_sources = {}

for metadata in metadatas:
    source = metadata["source"]
    chunk_index = metadata["chunk_index"]

    if source not in unique_sources:
        unique_sources[source] = []

    unique_sources[source].append(chunk_index)

for source, chunk_indexes in unique_sources.items():
    print(f"Document: {source}")
    print(f"Relevant chunks: {chunk_indexes}")
# import os
# from openai import OpenAI
# from dotenv import load_dotenv

# load_dotenv()
# client=OpenAI(api_key=os.getenv("GROQ_API_KEY"), base_url="https://api.groq.com/openai/v1",max_retries=0)

# MODEL="openai/gpt-oss-20b"


# def build_rag_prompt(context, question):
#     prompt = f"""
#     Answer using only the provided context.

#     If the answer is unavailable, say:
#     I don't have enough information in the provided documents.

#     Context:
#     {context}

#     Question:
#     {question}
#     """
#     return prompt


# documents = [
#     "Django is a Python framework.",
#     "Django ORM interacts with databases.",
#     "DRF helps build REST APIs."
# ]

# context = "\n".join(documents)
# question = "How does Django ORM work?"

# prompt = build_rag_prompt(context, question)

# print(prompt)

# def generate_rag_answer(prompt):
#     response = client.chat.completions.create(
#         model=MODEL,
#         messages=[
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.2
#     )

#     return response.choices[0].message.content

# answer = generate_rag_answer(prompt)
# print("Answer:", answer)