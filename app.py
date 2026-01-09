# app.py
from flask import Flask, render_template, jsonify
import speech_recognition as sr
import subprocess
import re

app = Flask(__name__)

def speak(text):
    subprocess.Popen(["python", "speak.py", text])

def recognize_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio)
        print("✅ You said:", command)
        return command.lower()
    except sr.UnknownValueError:
        speak("Sorry, I didn't understand.")
        return "Sorry, I didn't understand."
    except sr.RequestError:
        speak("Speech service is unavailable.")
        return "Speech service is unavailable."

def extract_numbers(text):
    return list(map(int, re.findall(r'\d+', text)))

def process_command(command):
    command = command.lower()
    result_text = ""

    if "add" in command or "sum" in command or "plus" in command:
        nums = extract_numbers(command)
        if len(nums) >= 2:
            result = nums[0] + nums[1]
            result_text = f"The result is {result}"
        else:
            result_text = "I couldn't find two numbers to add."

    elif "subtract" in command or "minus" in command:
        nums = extract_numbers(command)
        if len(nums) >= 2:
            result = nums[0] - nums[1]
            result_text = f"The result is {result}"
        else:
            result_text = "I couldn't find two numbers to subtract."

    elif "multiply" in command or "times" in command:
        nums = extract_numbers(command)
        if len(nums) >= 2:
            result = nums[0] * nums[1]
            result_text = f"The result is {result}"
        else:
            result_text = "I couldn't find two numbers to multiply."

    elif "divide" in command or "over" in command or "by" in command:
        nums = extract_numbers(command)
        if len(nums) >= 2:
            if nums[1] == 0:
                result_text = "Cannot divide by zero."
            else:
                result = nums[0] / nums[1]
                result_text = f"The result is {result}"
        else:
            result_text = "I couldn't find two numbers to divide."

    elif "hello" in command:
        result_text = "Hello there!"

    elif command:
        result_text = "You said: " + command

    else:
        result_text = "No valid command."

    speak(result_text)
    return result_text

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/listen", methods=["GET"])
def listen():
    command = recognize_speech()
    result = process_command(command)
    return jsonify({"status": "done", "command": command, "result": result})

if __name__ == "__main__":
    app.run(debug=True)
