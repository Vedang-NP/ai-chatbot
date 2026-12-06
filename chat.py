from ollama import chat

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        break
    response = chat(
        model="llama3.2",
        messages=[{"role": "user", "content": user_input}],
    )
    print("AI:", response["message"]["content"])