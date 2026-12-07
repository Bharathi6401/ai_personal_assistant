import os
from dotenv import load_dotenv
from google import genai
import math

load_dotenv()
client=genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL="gemini-embedding-001"
# text="I love python"

# response=client.models.embed_content(model=MODEL,contents=text)
# result=response.embeddings[0].values
# print(result)
# print(type(result))
# print(len(result))


# texts = [
#     "I love Python programming",
#     "I enjoy learning coding"
# ]

# response_a = client.models.embed_content(
#     model=MODEL,
#     contents=texts[0]
# )

# response_b = client.models.embed_content(
#     model=MODEL,
#     contents=texts[1]
# )

# vector_a = response_a.embeddings[0].values
# vector_b = response_b.embeddings[0].values

# print(len(vector_a))
# print(len(vector_b))
# dot_product=0
# for a,b in zip(vector_a,vector_b):
#     dot_product+=a*b

# magnitude_a=0

# for a in vector_a:
#     magnitude_a +=a **2

# magnitude_a=math.sqrt(magnitude_a)

# magnitude_b=0

# for b in vector_b:
#     magnitude_b +=b **2

# magnitude_b=math.sqrt(magnitude_b)


# cosine_similarity= dot_product/(magnitude_a * magnitude_b)

# print("Csosine_similarity :", cosine_similarity)
documents = [
    "I love Python programming",
    "I enjoy learning coding",
    "The weather is sunny today",
    "Python is useful for AI development"
]
def keyword_search(query, documents):
    results = []

    for document in documents:
        if query.lower() in document.lower():
            results.append(document)

    return results


# result = keyword_search("coding", documents)
# print(result)

# query = "I enjoy coding"

# response = client.models.embed_content(
#     model=MODEL,
#     contents=query
# )

# query_embedding = response.embeddings[0].values

# print(len(query_embedding))

# document_embeddings = []

# for document in documents:
#     response = client.models.embed_content(
#         model=MODEL,
#         contents=document
#     )

#     embedding = response.embeddings[0].values
#     document_embeddings.append(embedding)

# print(len(document_embeddings))

# similarity_scores = []

# for document_embedding in document_embeddings:

#     dot_product = 0

#     for a, b in zip(query_embedding, document_embedding):
#         dot_product += a * b

#     magnitude_a = 0
#     for a in query_embedding:
#         magnitude_a += a**2
#     magnitude_a = math.sqrt(magnitude_a)

#     magnitude_b = 0
#     for b in document_embedding:
#         magnitude_b += b**2

#     magnitude_b = math.sqrt(magnitude_b)

#     similarity = dot_product / (magnitude_a * magnitude_b)

#     similarity_scores.append(similarity)

# print(similarity_scores)
# highest_score=max(similarity_scores)
# print(highest_score)
# index=similarity_scores.index(highest_score)
# print(index)

# best_document = documents[index]

# print("Most relevant document:", best_document)
documents = [
    "I love Python programming",
    "I enjoy learning coding",
    "The weather is sunny today",
    "Python is useful for AI development"
]
# def semantic_search(query,documents):
#     response=client.models.embed_content(model=MODEL,contents=query)
#     query_embedding=response.embeddings[0].values
#     document_embeddings=[]
#     for document in documents:
#         response=client.models.embed_content(model=MODEL,contents=document)
#         embedding=response.embeddings[0].values
#         document_embeddings.append(embedding)

#     similarity_scores=[]
#     results=[]
#     for document_embedding in document_embeddings:
#         dot_product=0
#         for a,b in zip(query_embedding,document_embedding):
#             dot_product+=a*b

#         magnitude_a=0
#         for a in query_embedding:
#             magnitude_a +=a**2
#         magnitude_a=math.sqrt(magnitude_a)
#         magnitude_b=0
#         for b in document_embedding:
#             magnitude_b+=b**2
#         magnitude_b=math.sqrt(magnitude_b)

#         similarity=dot_product/(magnitude_a * magnitude_b)

#         similarity_scores.append(similarity)
#         results.append((similarity,document))
#     sorted_list=sorted(results,reverse=True)
#     return sorted_list[:3]


#     # highest_score=max(similarity_scores)
#     # index=similarity_scores.index(highest_score)
#     # best_document=documents[index]
#     # return best_document


        

# result = semantic_search("I enjoy coding", documents)

# print("Search result:", result)

def semantic_search(query,documents):
    response=client.models.embed_content(model=MODEL,contents=query)
    query_embedding=response.embeddings[0].values
    document_embeddings=[]
    for document in documents:
        response=client.models.embed_content(model=MODEL,contents=document)
        embedding=response.embeddings[0].values
        document_embeddings.append(embedding)

    similarity_scores=[]
    results=[]
    for document_embedding, document in zip(document_embeddings, documents):
        dot_product=0
        for a,b in zip(query_embedding,document_embedding):
            dot_product+=a*b

        magnitude_a=0
        for a in query_embedding:
            magnitude_a +=a**2
        magnitude_a=math.sqrt(magnitude_a)
        magnitude_b=0
        for b in document_embedding:
            magnitude_b+=b**2
        magnitude_b=math.sqrt(magnitude_b)

        similarity=dot_product/(magnitude_a * magnitude_b)

        similarity_scores.append(similarity)
        results.append((similarity,document))
    sorted_list=sorted(results,reverse=True)
    return sorted_list[:3]


    # highest_score=max(similarity_scores)
    # index=similarity_scores.index(highest_score)
    # best_document=documents[index]
    # return best_document


        

query = "I enjoy coding"

print("Keyword search:")
print(keyword_search(query, documents))

print("\nSemantic search:")
print(semantic_search(query, documents))