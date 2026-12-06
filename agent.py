import math
from datetime import datetime
from ollama import chat

def calculator(question):
    response = chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": "Reply with only a Python math expression, nothing else. Example: 25 * 4"},
            {"role": "user", "content": question},
        ],
    )
    expression = response["message"]["content"].strip()
    return str(eval(expression, {"__builtins__": {}}, {"sqrt": math.sqrt}))

def get_time():
    return datetime.now().strftime("%H:%M")

tools = {"calculator": calculator, "time": get_time}

question = input("Ask a question: ")

response = chat(
    model="llama3.2",
    messages=[
        {"role": "system", "content": "Reply with only one word: calculator if the question needs math, time if it asks the current time."},
        {"role": "user", "content": question},
    ],
)
tool_name = response["message"]["content"].strip().lower()
if tool_name == "time":
    print("Tool: time")
    print("Result:", get_time())
elif tool_name == "calculator":
    print("Tool: calculator")
    print("Result:", calculator(question))
else:
    print("No tool matched:", tool_name)