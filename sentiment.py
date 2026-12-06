from ollama import chat

def get_sentiment(text):
    prompt = f"Classify the sentiment of this text as positive, negative, or neutral. Reply with one word only.\n\nText: {text}"
    response = chat(
        model="llama3.2",
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"].strip()

if __name__ == "__main__":
    while True:
        text = input("Type a message (or exit): ")
        if text.lower() == "exit":
            break
        print("Sentiment:", get_sentiment(text))