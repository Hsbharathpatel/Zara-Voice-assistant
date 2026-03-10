import pyttsx3 as p
import speech_recognition as sr
from selenium_web import infow
from YT import *
import randfacts
from jokes import *
from weather import *
import datetime

engine= p.init()
rate=engine.getProperty('rate')
engine.setProperty('rate',150)
voices=engine.getProperty('voices')
engine.setProperty('voice',voices[1].id)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def wishme():
     hour=int(datetime.datetime.now().hour)
     if hour>0 and hour<12:
         return("good morning")
     elif hour>=12 and hour<16:
         return ("good afternoon")
     else:
         return("evening")

today_date=datetime.datetime.now()
r=sr.Recognizer()
speak("Namaskara "+wishme()+" i am your  assistant  zara  ")
speak("today is "+today_date.strftime("%d")+"of"+today_date.strftime("%B")+"and its currently"+(today_date.strftime("%Y")))
speak("temparature in mangaluru is"+ str(temp())+"degree celsius"+ "and with"+ str(des()))
speak("how are you?")
with sr.Microphone() as source:
    r.energy_threshold=10000
    r.adjust_for_ambient_noise(source,1.2)
    print("listening...")
    audio = r.listen(source)
    text = r.recognize_google(audio)
    print(text)
if "what" and "about" and"you" in text:
    speak("i am having good day")
speak("what can i do for you")



with sr.Microphone() as source:
    r.energy_threshold=10000
    r.adjust_for_ambient_noise(source,1.2)
    print("listening...")
    audio=r.listen(source)
    text2 =r.recognize_google(audio)

if "information" in text2:
    speak("you need information related to which topic? ")

    with sr.Microphone() as source:
        r.energy_threshold = 10000
        r.adjust_for_ambient_noise(source, 1.2)
        print("listening...")
        audio = r.listen(source)
        infor =r.recognize_google(audio)

    print("searching {} in wikipedia".format(infor))
    speak("searching {} in wikipedia".format(infor))

    assist = infow()
    assist.get_info(infor)
elif "play" and"video" in text2:
    speak("you wamt me to play which video??")
    with sr.Microphone() as source:
        r.energy_threshold = 10000
        r.adjust_for_ambient_noise(source, 1.2)
        print("listening...")
        audio = r.listen(source)
        vid = r.recognize_google(audio)
        print("playing {} on youtube".format(vid))
        speak("playing {} on youtube".format(vid))
        assist=music()
        assist.play(vid)
elif "fact" or "facts" in text2:
    speak("Sure sir")
    x=randfacts.get_fact()
    print(x)
    speak("did you know that,"+x)
elif "joke"or"jokes" in text2:
    speak("sure sir. get ready for some funn")
    print("sure sir. get ready for some funn")
    arr=joke()
    print(arr[0])
    speak(arr[0])
    print(arr[1])
    speak(arr[1])
