import speech_recognition as sr
import pyttsx3
import threading
import keyboard
from ollama import chat

engine = pyttsx3.init()
recognizer = sr.Recognizer()

with sr.Microphone() as source:
    print("Speak now...")
    audio = recognizer.listen(source)

text = recognizer.recognize_google(audio)
print("You said:", text)

response = chat(model="llama3.2", messages=[{"role": "user", "content": text}])
answer = response["message"]["content"]
print("AI:", answer)
print("Press S to stop speaking.")

def stop_on_key():
    while engine.isBusy():
        if keyboard.is_pressed("s"):
            engine.stop()
            break

engine.say(answer)
threading.Thread(target=stop_on_key, daemon=True).start()
engine.runAndWait()