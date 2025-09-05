import speech_recognition as sr
import webbrowser
import pyttsx3 
import youtuber
import musiclibrary
import requests

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "bf83b5be77ab3ce7007b6d99d05ea4ec"
def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(command):
    if "open google" in command.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "open youtube" in command.lower():
        speak("Opening  YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open facebook" in command.lower():
        speak("Opening Facebook")
        webbrowser.open("https://www.facebook.com")

    elif "open linkedin" in command.lower():
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")

    elif command.lower().startswith("youtuber"):
        y_name = command.lower().split(" ")[1]
        link = youtuber.name[y_name]
        webbrowser.open(link)
        speak(f"Opening {y_name}'s YouTube channel.")

    elif command.lower().startswith("play"):
        song_name = command.lower().split(" ")[1]
        link = musiclibrary.music[song_name]
        webbrowser.open(link)
        speak(f"Playing {song_name}.")

    elif "news" in command.lower():
        response = requests.get(f"https://gnews.io/api/v4/search?q=India&lang=en&max=5&apikey={newsapi}")

    # Extract and display headlines
        if response.status_code == 200:
            data = response.json()
            articles = data.get("articles", [])
            for article in articles:
                speak(article["title"])
        else:
            speak("Failed to retrieve news articles.")

if __name__ == "__main__":
    speak("Hello, I am your voice assistant. How can I help you today?")

while True:

    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)
            print("Recognizing...")
        word = recognizer.recognize_google(audio)
        if (word.lower() == "vision"):
            speak("yes sir, how can I help you?")

            with sr.Microphone() as source:
                print("Vision listening...")
                audio = recognizer.listen(source)
                command = recognizer.recognize_google(audio)

                processCommand(command)

    except sr.UnknownValueError:
        print("Sorry, could not understand your voice.")
    except sr.RequestError as e:
        print(f"Could not request results; {e}")
        