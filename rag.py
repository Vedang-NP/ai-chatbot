import math
from ollama import chat, embeddings

def get_embedding(text):
    return embeddings(model="nomic-embed-text", prompt=text)["embedding"]

def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)

with open("notes.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

line_embeddings = [(line, get_embedding(line)) for line in lines]

question = input("Ask about me: ")
q_embedding = get_embedding(question)

ranked = sorted(line_embeddings, key=lambda item: cosine_similarity(q_embedding, item[1]), reverse=True)
best_lines = [line for line, _ in ranked[:2]]
context = "\n".join(best_lines)

response = chat(
    model="llama3.2",
    messages=[
        {"role": "system", "content": "Answer only using these notes:\n" + context},
        {"role": "user", "content": question},
    ],
)
print("AI:", response["message"]["content"])