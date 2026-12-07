import math

vector_a = [1, 2]
vector_b = [2, 3]

cosine_similarity = (
    (vector_a[0] * vector_b[0]) + (vector_a[1] * vector_b[1])
) / (
    math.sqrt(vector_a[0]**2 + vector_a[1]**2) *
    math.sqrt(vector_b[0]**2 + vector_b[1]**2)
)

print(cosine_similarity)


# vector_a = [0.2, 0.5, 0.8]
# vector_b = [0.1, 0.3, 0.5, 0.7]

# print(len(vector_a))
# print(len(vector_b))

# if len(vector_a)> len(vector_b):
#     print("Vector a has more dimensions")
# else:
#     print("Vector b has more dimensions")