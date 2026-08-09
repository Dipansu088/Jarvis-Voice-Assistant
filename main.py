import speech_recognition as sr
import webbrowser
import data.musicLibrary as musicLibrary
import requests
import os
from dotenv import load_dotenv
from data.websites import website_Links
import datetime
import uuid
import subprocess
import platform
import pyautogui
import pyttsx3


load_dotenv()
NEWS_API_KEY=os.getenv("NEWS_API_KEY")


recognizer=sr.Recognizer()
url=f"https://newsapi.org/v2/top-headlines?sources=bbc-news&apiKey={NEWS_API_KEY}"


import pyttsx3

def speak(text):
    engine = pyttsx3.init()          
    engine.setProperty('rate', 175)
    engine.setProperty('volume', 1.0)
    voices=engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.say(text)
    engine.runAndWait()
    engine.stop()  
    
def handleSystemCommand(c):
    c=c.lower()
    os_name=platform.system()
    
    if "volume up" in c:
        pyautogui.press("volumeup",presses=10)
        speak("Volume Increased.")
        
    elif "volume down" in c:
        pyautogui.press("volumedown",presses=10)
        speak("Volume decreased.")
        
    elif "mute" in c:
        pyautogui.press("volumemute")
        speak("Muted.")
        
    elif "screenshot" in c:
        screenshot=pyautogui.screenshot()
        filename=f"screenshots/screenshot_{uuid.uuid4()}.png"
        screenshot.save(filename)
        speak(f"Screenshot saved.")
        print(f"Saved as: {filename}")
        
    elif "open calculator" in c:
        speak("Opening Calculator")
        if os_name=="Windows":
            subprocess.Popen(["calc.exe"])  
        elif os_name == "Darwin":
            subprocess.Popen(["open", "-a", "Calculator"])
    
    elif "open file explorer" in c or "open explorer" in c:
        speak("Opening file explorer.")
        if os_name=="Windows":
            subprocess.Popen(["explorer.exe"])
        elif os_name=="Darwin":
            subprocess.Popen(["open","."])
        else:
            subprocess.Popen(["nautilus"])
    
    else:
        return False
    return True
    
def processCommand(c):
    for site in website_Links:
        if f"open {site}" in c.lower():
            speak(f"opening {site}")
            webbrowser.open(website_Links[site])
            return
            
    if c.lower().startswith("play"):
        try:
            song = c.lower().replace("play", "").strip()
            link=musicLibrary.music[song]
            speak(f"playing {song}")
            webbrowser.open(link)
        except:
            speak(f"{song} not found in library.")
        
    elif "time" in c.lower():
        now=datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {now}")
    
    elif "date" in c.lower():
        today=datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today is {today}")

    elif any(phrase in c.lower() for phrase in ["who made you","who created you","who built you"]):
        speak(f"I was created by Deepansu Pattnayak.")
    
    elif any(phrase in c.lower() for phrase in ["whos your owner","who is your owner","who is your master","whos your master"]):
        speak(f"My owner is Deepansu Pattnayak!")
        
    elif "how are you" in c.lower():
        speak(f"I am functioning perfectly.")
        
    elif any(phrase in c.lower() for phrase in ["get news","news","headlines","today's news"]):
        response = requests.get(url)
        print("Status Code:", response.status_code)
        print(response.text)
        
        if response.status_code == 200:
            data = response.json()
            articles = data.get("articles", [])
            print("\nTop Headlines:\n")
            
            for index, article in enumerate(articles[::], start=1):
                headline = article["title"]
                print(f"{index}. {headline}")
                speak(headline)
                
    elif any(phrase in c.lower() for phrase in ["who is dipanshu", "who's dipanshu", "who's depanshu", "who is depansu","who is deepanshu","who is Deepanshu"]):
        info="Deepansu Pattnayak is my owner. He is a BCA 2026 Graduate from Centurion University. He's An aspiring software engineer. He has a good knowledge in python, My SQL, frontend development, and blockchain fundamentals. His first mega project was me - Jarvis: A Desktop Voice Assistant for basic desktop tasks."
        speak(f"{info}")
        
    elif handleSystemCommand(c):
        pass
    
    elif "stop" in c.lower() or "exit" in c.lower():
        speak(f"Good bye")
        exit()
        
    else:
        error="command not recognized, speak clear and loud"
        speak(f"{error}")
    

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    # speak("Test 1")
    # speak("test 2")
    while True:

        print("Recognizing....")

        try:
            print("Listening...")
            with sr.Microphone() as source: 
                recognizer.adjust_for_ambient_noise(source,duration=1)  
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
            word= recognizer.recognize_google(audio)
            print(word)
            print("Calling speak now...")

            if "jarvis" in word.lower():
                speak("Ya?")
                #listen for command
                with sr.Microphone() as source:
                    recognizer.adjust_for_ambient_noise(source,duration=1)
                    print("Jarvis Active...")
                    audio = recognizer.listen(source)
                    command= recognizer.recognize_google(audio)
                    processCommand(command)
                
                
                
        except Exception as e:
            print("Error; {0}".format(e))