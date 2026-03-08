                               #  Jarvis Virtual Assistance  #


#  Jarvis Virtual Assistance  #

import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import pywhatkit
from openai import OpenAI
from gtts import gTTS
import pygame
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
newsapi = os.getenv("NEWS_API_KEY")

# Initialize recognizer
r = sr.Recognizer()

# Initialize speech engine
engine = pyttsx3.init()


# -------- TEXT TO SPEECH --------
def speak(text):
    engine.say(text)
    engine.runAndWait()


# -------- OPTIONAL GOOGLE TTS --------
def speak_online(text):
    tts = gTTS(text)
    tts.save("voice.mp3")

    pygame.mixer.init()
    pygame.mixer.music.load("voice.mp3")
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        continue

    pygame.mixer.music.unload()
    os.remove("voice.mp3")


# -------- OPENAI PROCESS --------
def aiprocess(command):

    client = OpenAI(api_key=api_key)

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a virtual assistant named Jarvis. Give short responses."
            },
            {
                "role": "user",
                "content": command
            }
        ]
    )

    return completion.choices[0].message.content


# -------- COMMAND PROCESSING --------
def processCommand(c):

    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")

    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")

    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")

    # ⭐ PLAY ANY SONG
    elif c.startswith("play"):

        song = c.replace("play", "").strip()

        speak(f"Playing {song}")

        pywhatkit.playonyt(song)

    # ⭐ GET NEWS
    elif "news" in c:

        speak("Fetching the latest news")

        response = requests.get(
            f"https://newsdata.io/api/1/latest?apikey={newsapi}&country=in&language=en"
        )

        if response.status_code == 200:

            data = response.json()
            articles = data.get("results", [])

            if articles:

                for article in articles[:5]:
                    title = article.get("title")
                    print(title)
                    speak(title)

            else:
                speak("Sorry, I could not find any news right now")

        else:
            speak("Unable to fetch news")

    else:

        output = aiprocess(c)
        speak(output)


# -------- MAIN PROGRAM --------
if __name__ == "__main__":

    speak("Initializing Jarvis")

    while True:

        try:

            with sr.Microphone() as source:

                print("Listening for wake word...")
                r.adjust_for_ambient_noise(source)

                audio = r.listen(source, timeout=5, phrase_time_limit=3)

            word = r.recognize_google(audio).lower()

            print("Heard:", word)   # ⭐ DEBUG LINE

            # ⭐ WAKE WORD FIX
            if "jarvis" in word:

                speak("Yes, I am listening")

                with sr.Microphone() as source:

                    print("Jarvis Active...")
                    r.adjust_for_ambient_noise(source)

                    audio = r.listen(source)

                command = r.recognize_google(audio).lower()

                print("Command:", command)

                processCommand(command)

        except sr.WaitTimeoutError:
            print("Timeout: No speech detected")

        except sr.UnknownValueError:
            print("Could not understand audio")

        except Exception as e:
            print("Error:", e)










































































