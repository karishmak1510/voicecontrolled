import speech_recognition as sr
import pyttsx3
import re

# Text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Voice input function
def get_voice_input(timeout=5, phrase_time_limit=7):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... 🎙️")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            command = recognizer.recognize_google(audio)
            print("You said:", command)
            return command.lower()
        except sr.UnknownValueError:
            speak("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            speak("Speech service error.")
            return ""
        except sr.WaitTimeoutError:
            speak("You were silent.")
            return ""

# Extract operations from voice command
def extract_operations(command):
    command = command.replace("into", "multiply").replace("by", "divide")
    operations = []

    # Match standard pattern: "10 plus 5"
    matches = re.findall(r'(\d+)\s*(plus|add|minus|subtract|multiply|times|divide|divided)\s*(\d+)', command)
    for a, op, b in matches:
        operations.append((int(a), op, int(b)))

    # Match alternate pattern: "add 10 and 5"
    alt_matches = re.findall(r'(add|plus|subtract|minus|multiply|times|divide|divided)\s*(\d+)\s*(and)?\s*(\d+)', command)
    for op, a, _, b in alt_matches:
        operations.append((int(a), op, int(b)))

    return operations

# Perform basic math operations
def perform_operation(a, op, b):
    try:
        if op in ["add", "plus"]:
            return a + b
        elif op in ["subtract", "minus"]:
            return a - b
        elif op in ["multiply", "times"]:
            return a * b
        elif op in ["divide", "divided"]:
            return a / b if b != 0 else "undefined"
    except:
        return 0

# ---------------- MAIN PROGRAM ----------------

speak("Say 'start' to begin. Say 'exit' anytime to quit.")
all_results = []

while True:
    command = get_voice_input()
    print("Raw command:", command)

    if "exit" in command or "quit" in command:
        speak("Exiting the calculator. Thank you!")
        break

    elif "start" in command:
        results = []
        speak("Calculator started. Say your operations. Say 'over' when done.")

        while True:
            voice_input = get_voice_input()
            print("Raw input inside loop:", voice_input)

            if "exit" in voice_input or "quit" in voice_input:
                speak("Exiting the calculator. Thank you!")
                exit()

            elif "over" in voice_input:
                speak("Input ended. Say 'complete' to get the total.")
                break

            operations = extract_operations(voice_input)
            if not operations:
                speak("No valid operation found.")
            else:
                for a, op, b in operations:
                    result = perform_operation(a, op, b)
                    if isinstance(result, (int, float)):
                        results.append(result)
                        speak(f"{a} {op} {b} equals {result}")
                    else:
                        speak("Invalid calculation.")

        all_results = results

    elif "complete" in command:
        if all_results:
            total = sum(all_results)
            speak(f"The total of all results is {total}")
            all_results = []
        else:
            speak("No operations were performed yet.")

    elif command.strip() == "":
        continue

    else:
        speak("Please say start, complete, or exit.")
