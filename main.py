import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")


#pip install pocketsphinx 

recognizer = sr.Recognizer()
engine = pyttsx3.init()    
newsapi = os.getenv("NEWS_API_KEY")

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS('hello')
    tts.save('hello.mp3')

    # Initialize pygame mixer
    pygame.mixer.init()

    # Load MP3 file
    pygame.mixer.music.load("hello.mp3")

    # Play the music
    pygame.mixer.music.play()

    # Keep program running until music finishes
    while pygame.mixer.music.get_busy():
        continue

    pygame.mixer.music.unload()
    os.remove("hello.mp3")


def aiprocess(command):
    client = OpenAI(api_key=api_key)

    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a virtual assistant named skilled in general tasks like Alexa and Google cloud. Give short responses please."},
            {"role": "user", "content": command}
        ]
    )

    return completion.choices[0].message.content

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open Facebook" in c.lower():
        webbrowser.open("https://Facebook.com")
    elif "open Youtube" in c.lower():
        webbrowser.open("https://Youtube.com")
    elif "open Linkedin" in c.lower():
        webbrowser.open("https://Linkedin.com")
    elif c.lower().startwith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    
    elif "news" in c.lower():
        r = requests.get("https://newsdata.io/api/1/latest?apikey=pub_686b2fb255df48279cb25017d9289e38")
        if r.status_code == 200:
            # parse the JSON response
            data = r.json()
            
            # Extract the articles
            articles = data.get('articles', [])
            
            # print the headlines
            for article in articles:
                speak_old(article['title'])
    
    else:
         #Let OpenAI handle the request
         output = aiprocess(c)
         speak_old(output)

if __name__ == "__main__":
    speak_old("Initializing Jarvis.....")
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening.....")
            audio = r.listen(source, timeout = 4, phrase_time_limit=3)
        
        
        print("recognizing....")
        try:
            with sr.Microphone() as source:
                print("Listening.....")
                audio = r.listen(source, timeout = 4, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):   
                speak_old("Ya I am Listening")
                #Listen for command
                with sr.Microphone() as source:
                      print("Jarvis Active....")
                      audio = r.listen(source)
                      command = r.recognize_google(audio)

                      processCommand(command)
        
        except Exception as e:
            print("Error; {0}".format(e))




    














































































