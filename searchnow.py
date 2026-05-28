# import speech_recognition
# import pyttsx3
# import pywhatkit
# import webbrowser


# def takeCommand():
#     r = speech_recognition.Recognizer()
#     with speech_recognition.Microphone() as source:
#         print("Listening.....")
#         r.pause_threshold = 1
#         r.energy_threshold = 300
#         audio = r.listen(source,0,4)
#     try:
#         print("Understanding..")
#         query  = r.recognize_google(audio,language='en-in')
#         print(f"You Said: {query}\n")
#     except Exception as e:
#         print("Say that again")
#         return "None"
#     return query

# query = takeCommand().lower()

# engine = pyttsx3.init("sapi5")
# voices = engine.getProperty("voices")
# engine.setProperty("voice", voices[0].id)
# engine.setProperty("rate",170)

# def speak(audio):
#     engine.say(audio)
#     engine.runAndWait()

# def searchGoogle(query):

#     if "google" in query:
#         import wikipedia as googleScrap
#         query = query.replace("lux","")
#         query = query.replace("google search","")
#         query = query.replace("google","")
#         speak("This is what I found on google")

#         try:
#             pywhatkit.search(query)
#             result = googleScrap.summary(query,1)
#             speak(result)

#         except:
#             speak("No speakable output available")

# def searchYoutube(query):

#     if "youtube" in query:
#         speak("This is what I found for your search!") 
#         query = query.replace("youtube search","")
#         query = query.replace("youtube","")
#         query = query.replace("lux","")
#         web  = "https://www.youtube.com/results?search_query=" + query
#         webbrowser.open(web)
#         pywhatkit.playonyt(query)
#         speak("Done, Sir")

import pyttsx3
import pywhatkit
import webbrowser
import wikipedia

engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def searchGoogle(query):
    if "google" in query:
        query = query.replace("lux", "")
        query = query.replace("google search", "")
        query = query.replace("google", "")
        speak("This is what I found on Google")

        try:
            pywhatkit.search(query)
            result = wikipedia.summary(query, 1)
            speak(result)
        except:
            speak("No speakable output available")

def searchYoutube(query):
    if "youtube" in query:
        speak("This is what I found for your search")
        query = query.replace("youtube search", "")
        query = query.replace("youtube", "")
        query = query.replace("lux", "")
        webbrowser.open(
            "https://www.youtube.com/results?search_query=" + query
        )
        pywhatkit.playonyt(query)
        speak("Done, sir")
