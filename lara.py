# import pyttsx3
# import speech_recognition as sr
# from searchnow import searchGoogle
# from searchnow import searchYoutube

# import datetime
# from dictapp import openappweb
# from dictapp import closeappweb
# import pyautogui
# import os
# from gui import ui
# import sys
# from PyQt5.QtWidgets import QApplication


# engine = pyttsx3.init("sapi5")
# voices = engine.getProperty("voices")
# engine.setProperty("voice", voices[0].id)
# engine.setProperty("rate", 170)

# def speak(text):
#     engine.say(text)
#     engine.runAndWait()

# def takeCommand():
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening.....")
#         r.pause_threshold = 1
#         r.energy_threshold = 300
#         audio = r.listen(source, 0, 4)

#     try:
#         print("Understanding..")
#         query = r.recognize_google(audio, language='en-in')
#         print(f"You Said: {query}\n")
#         return query
#     except:
#         print("Say that again")
#         return ""

# # if __name__ == "__main__":
# #     while True:
# #         query = takeCommand().lower()

# #         if "lara" in query:
# #             from wakeword import wakeword
# #             wakeword()

# #             while True:
# #                 query = takeCommand().lower()

# #                 if "go to sleep" in query:
# #                     speak("Ok sir, you can call me anytime")
# #                     break

# #                 elif "google" in query:
# #                     searchGoogle(query)

# #                 elif "open" in query:   #EASY METHOD
# #                     query = query.replace("open","")
# #                     query = query.replace("lara","")
# #                     pyautogui.press("super")
# #                     pyautogui.typewrite(query)
# #                     pyautogui.sleep(2)
# #                     pyautogui.press("enter") 

# #                 elif "youtube" in query:
# #                     searchYoutube(query)
# #                 elif "pause" in query:
# #                     pyautogui.press("k")
# #                     speak("video paused")
# #                 elif "play" in query:
# #                     pyautogui.press("k")
# #                     speak("video played")
# #                 elif "mute" in query:
# #                     pyautogui.press("m")
# #                     speak("video muted")

# #                 elif "volume up" in query:
# #                     from keyboard import volumeup
# #                     speak("Turning volume up,sir")
# #                     volumeup()
# #                 elif "volume down" in query:
# #                     from keyboard import volumedown
# #                     speak("Turning volume down, sir")
# #                     volumedown()
                
# #                 elif "open" in query:
# #                     openappweb(query)

# #                 elif "close" in query:
# #                     closeappweb(query)
               
#                 # elif "the time" in query:
#                 #  strTime = datetime.datetime.now().strftime("%H:%M")    
#                 #  speak(f"Sir, the time is {strTime}")
                
#                 # elif "shutdown the system" in query:
                    
#                 #     query = query.replace("lux","")
#                 #     speak("Are You sure you want to shutdown")
#                 #     shutdown = input("Do you wish to shutdown your computer? (yes/no)")
#                 #     if shutdown == "yes":
#                 #         os.system("shutdown /s /t 1")

#                 #     elif shutdown == "no":
#                 #         break
#                 # elif "screenshot" in query:
#                 #     query = query.replace("take","")
#                 #     query = query.replace("lara","")
#                 #     query = query.replace("hey","")
#                 #     im = pyautogui.screenshot()
#                 #     im.save("ss.jpg")

#                 # elif "exit" in query or "bye" in query:
#                 #     speak("Goodbye sir!")
#                 #     exit()

# if __name__ == "__main__":

#     app = QApplication(sys.argv)
#     ui = ui()
#     ui.hide_ui()
#     while True:
#         query = takeCommand().lower()

#         if "hey lara" in query:
#             ui.show_ui()
#             from wakeword import wakeword
#             wakeword()

#             while True:
#                 query = takeCommand().lower()

#                 if "go to sleep" in query:
#                     speak("Ok sir, you can call me anytime")
#                     ui.hide_ui()
#                     break

#                 elif "google" in query:
#                     searchGoogle(query)

#                 elif "open" in query:   #EASY METHOD
#                     query = query.replace("open","")
#                     query = query.replace("lara","")
#                     pyautogui.press("super")
#                     pyautogui.typewrite(query)
#                     pyautogui.sleep(2)
#                     pyautogui.press("enter") 

#                 elif "youtube" in query:
#                     searchYoutube(query)
#                 elif "pause" in query:
#                     pyautogui.press("k")
#                     speak("video paused")
#                 elif "play" in query:
#                     pyautogui.press("k")
#                     speak("video played")
#                 elif "mute" in query:
#                     pyautogui.press("m")
#                     speak("video muted")

#                 elif "volume up" in query:
#                     from keyboard import volumeup
#                     speak("Turning volume up,sir")
#                     volumeup()
#                 elif "volume down" in query:
#                     from keyboard import volumedown
#                     speak("Turning volume down, sir")
#                     volumedown()
                
#                 elif "open" in query:
#                     openappweb(query)

#                 elif "close" in query:
#                     closeappweb(query)
            
#                 elif "the time" in query:
#                  strTime = datetime.datetime.now().strftime("%H:%M")    
#                  speak(f"Sir, the time is {strTime}")
                
#                 elif "shutdown the system" in query:
                    
#                     query = query.replace("lara","")
#                     speak("Are You sure you want to shutdown")
#                     shutdown = input("Do you wish to shutdown your computer? (yes/no)")
#                     if shutdown == "yes":
#                         os.system("shutdown /s /t 1")

#                     elif shutdown == "no":
#                         break
#                 elif "screenshot" in query:
#                     query = query.replace("take","")
#                     query = query.replace("lara","")
#                     query = query.replace("hey","")
#                     im = pyautogui.screenshot()
#                     im.save("ss.jpg")

#                 elif "exit" in query or "bye" in query:
#                     speak("Goodbye sir!")
#                     exit()


# import speech_recognition as sr
# from searchnow import searchGoogle
# from searchnow import searchYoutube
# import datetime
# from dictapp import openappweb
# from dictapp import closeappweb
# import pyautogui
# import os
# from playsound import playsound


# # SPEAK FUNCTION USING YOUR VOICE CLIPS
# def speak(text):
#     text = text.lower()
#     base_path = "voice_clips"

#     if "good morning" in text:
#         playsound(os.path.join(base_path, "good_morning.wav"))

#     elif "good afternoon" in text:
#         playsound(os.path.join(base_path, "good_afternoon.wav"))

#     elif "good evening" in text:
#         playsound(os.path.join(base_path, "good_evening.wav"))

#     elif "ready" in text or "how can i help" in text:
#         playsound(os.path.join(base_path, "ready.wav"))

#     elif "go to sleep" in text:
#         playsound(os.path.join(base_path, "sleep.wav"))

#     elif "goodbye" in text:
#         playsound(os.path.join(base_path, "goodbye.wav"))


# # VOICE COMMAND FUNCTION
# def takeCommand():
#     r = sr.Recognizer()

#     with sr.Microphone() as source:
#         print("Listening...")
#         r.pause_threshold = 1
#         r.energy_threshold = 300
#         audio = r.listen(source, 0, 4)

#     try:
#         print("Understanding...")
#         query = r.recognize_google(audio, language="en-in")
#         print(f"You Said: {query}\n")
#         return query

#     except:
#         print("Say that again")
#         return ""


# # MAIN PROGRAM
# if __name__ == "__main__":

#     while True:
#         query = takeCommand().lower()

#         if "hey lara" in query:

#             from wakeword import wakeword
#             wakeword()

#             while True:
#                 query = takeCommand().lower()

#                 if "go to sleep" in query:
#                     speak("go to sleep")
#                     break

#                 elif "google" in query:
#                     searchGoogle(query)

#                 elif "youtube" in query:
#                     searchYoutube(query)

#                 elif "open" in query:
#                     query = query.replace("open", "")
#                     query = query.replace("lara", "")

#                     pyautogui.press("super")
#                     pyautogui.typewrite(query)
#                     pyautogui.sleep(2)
#                     pyautogui.press("enter")

#                 elif "pause" in query:
#                     pyautogui.press("k")

#                 elif "play" in query:
#                     pyautogui.press("k")

#                 elif "mute" in query:
#                     pyautogui.press("m")

#                 elif "increase volume" in query:
#                     from keyboard import volumeup
#                     volumeup()

#                 elif "decrease volume" in query:
#                     from keyboard import volumedown
#                     volumedown()

#                 elif "search" in query:
#                     openappweb(query)

#                 elif "close" in query:
#                     closeappweb(query)

#                 elif "the time" in query:
#                     strTime = datetime.datetime.now().strftime("%H:%M")
#                     print("Time:", strTime)

#                 elif "shutdown the system" in query:

#                     speak("go to sleep")

#                     shutdown = input(
#                         "Do you wish to shutdown your computer? (yes/no): ")

#                     if shutdown == "yes":
#                         os.system("shutdown /s /t 1")

#                     elif shutdown == "no":
#                         break

#                 elif "screenshot" in query:

#                     im = pyautogui.screenshot()
#                     im.save("ss.jpg")

#                 elif "exit" in query or "bye" in query:
#                     speak("goodbye")
#                     exit()

# import pyttsx3
# import speech_recognition as sr
# from searchnow import searchGoogle
# from searchnow import searchYoutube
# import datetime
# from dictapp import openappweb
# from dictapp import closeappweb
# import pyautogui
# import os
# from gui import SiriUI
# import sys
# from PyQt5.QtWidgets import QApplication


# engine = pyttsx3.init("sapi5")
# voices = engine.getProperty("voices")
# engine.setProperty("voice", voices[0].id)
# engine.setProperty("rate", 170)

# def speak(text):
#     engine.say(text)
#     engine.runAndWait()

# def takeCommand():
#     r = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening.....")
#         r.pause_threshold = 1
#         r.energy_threshold = 300
#         audio = r.listen(source, 0, 4)

#     try:
#         print("Understanding..")
#         query = r.recognize_google(audio, language='en-in')
#         print(f"You Said: {query}\n")
#         return query
#     except:
#         print("Say that again")
#         return ""

# if __name__ == "__main__":

#     app = QApplication(sys.argv)
#     ui = SiriUI()
#     ui.hide_ui()
#     while True:
#         query = takeCommand().lower()

#         if "lara" in query:
#             ui.show_ui()
#             from wakeword import wakeword
#             wakeword()

#             while True:
#                 query = takeCommand().lower()

#                 if "go to sleep" in query:
#                     speak("Ok sir, you can call me anytime")
#                     ui.hide_ui()
#                     break

#                 elif "google" in query:
#                     searchGoogle(query)

#                 elif "open" in query:   #EASY METHOD
#                     query = query.replace("open","")
#                     query = query.replace("lux","")
#                     pyautogui.press("super")
#                     pyautogui.typewrite(query)
#                     pyautogui.sleep(2)
#                     pyautogui.press("enter") 

#                 elif "youtube" in query:
#                     searchYoutube(query)
#                 elif "pause" in query:
#                     pyautogui.press("k")
#                     speak("video paused")
#                 elif "play" in query:
#                     pyautogui.press("k")
#                     speak("video played")
#                 elif "mute" in query:
#                     pyautogui.press("m")
#                     speak("video muted")

#                 elif "increase volume" in query:
#                     from keyboard import volumeup
#                     speak("Turning volume up,sir")
#                     volumeup()
#                 elif "decrease volume" in query:
#                     from keyboard import volumedown
#                     speak("Turning volume down, sir")
#                     volumedown()
                
#                 elif "open" in query:
#                     openappweb(query)

#                 elif "close" in query:
#                     closeappweb(query)
            
#                 elif "the time" in query:
#                  strTime = datetime.datetime.now().strftime("%H:%M")    
#                  speak(f"Sir, the time is {strTime}")
                
#                 elif "shutdown the system" in query:
                    
#                     query = query.replace("lara","")
#                     speak("Are You sure you want to shutdown")
#                     shutdown = input("Do you wish to shutdown your computer? (yes/no)")
#                     if shutdown == "yes":
#                         os.system("shutdown /s /t 1")

#                     elif shutdown == "no":
#                         break
#                 elif "screenshot" in query:
#                     query = query.replace("take","")
#                     query = query.replace("lara","")
#                     query = query.replace("hey","")
#                     im = pyautogui.screenshot()
#                     im.save("ss.jpg")

#                 elif "exit" in query or "bye" in query:
#                     speak("Goodbye sir!")
#                     exit()

import pyttsx3
import speech_recognition as sr
import datetime
import pyautogui
import os
import threading
import sys

from searchnow import searchGoogle, searchYoutube
from dictapp import openappweb, closeappweb
from gui import SiriUI
from PyQt5.QtWidgets import QApplication

# -------------------- VOICE ENGINE --------------------
engine = pyttsx3.init("sapi5")
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[0].id)
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# -------------------- TAKE COMMAND --------------------
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source, 0, 4)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print("You said:", query)
        return query.lower()
    except:
        return ""

# -------------------- WAKE WORD GREETING --------------------
def wakeword():
    hour = int(datetime.datetime.now().hour)

    if 0 <= hour < 12:
        speak("Good morning sir")
    elif 12 <= hour < 18:
        speak("Good afternoon sir")
    else:
        speak("Good evening sir")

    speak("How can I help you?")

# -------------------- ASSISTANT MODE --------------------
def run_assistant():
    while True:
        query = takeCommand()

        if "go to sleep" in query:
            speak("Going to sleep")
            ui.hide_ui()
            break

        elif "google" in query:
            searchGoogle(query)

        elif "youtube" in query:
            searchYoutube(query)

        elif "open" in query:
            query = query.replace("open", "")
            pyautogui.press("super")
            pyautogui.typewrite(query)
            pyautogui.sleep(2)
            pyautogui.press("enter")

        elif "open" in query:
            openappweb(query)

        elif "close" in query:
            closeappweb(query)

        elif "the time" in query:
            strTime = datetime.datetime.now().strftime("%H:%M")
            speak(f"Sir, the time is {strTime}")

        elif "pause" in query:
            pyautogui.press("k")

        elif "play" in query:
            pyautogui.press("k")

        elif "mute" in query:
            pyautogui.press("m")

        elif "screenshot" in query:
            im = pyautogui.screenshot()
            im.save("ss.jpg")
            speak("Screenshot taken")

        elif "shutdown the system" in query:
            speak("Are you sure?")
            shutdown = input("Shutdown? (yes/no): ")
            if shutdown == "yes":
                os.system("shutdown /s /t 1")

        elif "exit" in query or "bye" in query:
            speak("Goodbye sir!")
            os._exit(0)

# -------------------- BACKGROUND LISTENER --------------------
def background_listener():
    print("Background listener started...")
    while True:
        query = takeCommand()

        if "lara" in query:
            print("Wake word detected!")
            ui.show_ui()
            wakeword()
            run_assistant()

# -------------------- MAIN --------------------
if __name__ == "__main__":
    import time
    time.sleep(10)
    app = QApplication(sys.argv)

    ui = SiriUI()
    ui.hide_ui()

    # Start background thread
    t = threading.Thread(target=background_listener)
    t.daemon = False
    t.start()

    sys.exit(app.exec_())