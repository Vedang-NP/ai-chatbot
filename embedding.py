import math
from ollama import embeddings

def get_embedding(text):
    return embeddings(model="nomic-embed-text", prompt=text)["embedding"]

def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)

if __name__ == "__main__":
    s1 = get_embedding("I love learning Python")
    s2 = get_embedding("Programming is fun")
    s3 = get_embedding("I am eating pizza")
    print("Python vs Programming:", cosine_similarity(s1, s2))
    print("Python vs Pizza:", cosine_similarity(s1, s3))