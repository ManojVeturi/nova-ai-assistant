import speech_recognition as sr
import subprocess
import datetime
import webbrowser
from tools.apps import open_firefox, open_terminal, open_files
from ai.brain import think

VOICE = "./piper/voices/en_US-amy-medium.onnx"

def speak(text):
    subprocess.run(
        f'echo "{text}" | piper --model {VOICE} --output_file reply.wav',
        shell=True
    )
    subprocess.run("aplay reply.wav", shell=True)

r = sr.Recognizer()

speak("Assistant ready")

while True:
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio).lower()
        print(command)

        if "open code" in command:
            subprocess.Popen(["code"])
            speak("Opening VS Code")

        elif "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {now}")

        elif "youtube" in command:
            webbrowser.open("https://youtube.com")
            speak("Opening YouTube")
            
        elif "open firefox" in command:
            open_firefox()
            speak("Opening Firefox")

        elif "open terminal" in command:
            open_terminal()
            speak("Opening Terminal")

        elif "open files" in command:
            open_files()
            speak("Opening Files")
            
        elif "open downloads" in command:
            subprocess.Popen(["nautilus", "/home/manoj-veturi/Downloads"])
            speak("Opening Downloads")

        elif "open documents" in command:
            subprocess.Popen(["nautilus", "/home/manoj-veturi/Documents"])
            speak("Opening Documents")

        elif "shutdown" in command:
            speak("Shutting down")
            subprocess.run(["shutdown", "now"])

        elif "stop" in command:
            speak("Goodbye Manoj")
            break
            
        elif "search google for" in command:
            query = command.replace("search google for", "").strip()

            webbrowser.open(
                f"https://www.google.com/search?q={query}"
            )

            speak(f"Searching Google for {query}")
            
        elif "search youtube for" in command:
            query = command.replace(
                "search youtube for",
                ""
            ).strip()

            webbrowser.open(
                f"https://www.youtube.com/results?search_query={query}"
            )

            speak(f"Searching YouTube for {query}")

        else:
            response = think(command)

            print("\nAmy:", response)

            speak(response)
        
        
    except Exception as e:
        print(e)
