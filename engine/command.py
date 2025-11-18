import pyttsx3 as p 
import speech_recognition as sr 
import eel

from engine.features import extract_weather_city, get_date, get_time, get_weather,search_on_google
from engine.utils import speak






def takecommand():
    # Initialize the speech recognizer
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            eel.DisplayMessage('listening....')
            recognizer.energy_threshold = 10000
            recognizer.adjust_for_ambient_noise(source, 1.2)
            audio = recognizer.listen(source, 10, 6)
        

        try:
            
            print('recognizing....')
            eel.DisplayMessage('recognizing....')
            query = recognizer.recognize_google(audio,language='en-in')
            print(f"user said:{query}")
            eel.DisplayMessage(query)
           
            return query
            
        except sr.UnknownValueError:
            speak("Sorry, I did not understand that.")
            return None
            
        except sr.RequestError:
            speak("Could not request results; check your network connection.")
            return None
        eel.homepage()


@eel.expose
def AllCommands(message=1):
    if message == 1:
        query = takecommand().lower()
        print(query)
        eel.senderText(query)
    else:
        query = message
        eel.senderText(query)
    try:
        if "open" in query:
            from engine.features import openCommand
            openCommand(query)
        elif 'on youtube'in query or 'play' in query or 'song' in query:
          from engine.features import playYoutube
          playYoutube(query)
        elif "send message" in query or "phone call" in query or "video call" in query:
            from engine.features import findContact, whatsApp
            contact_no, name = findContact(query)
            message = ''

            if contact_no:
                flag = None

                if "send message" in query:
                    flag = 'message'
                    speak('What message to send?')
                    message = takecommand()
                elif "phone call" in query:
                    flag = 'call'
                elif "video call" in query:
                    flag = 'video call'

                if flag:
                    whatsApp(contact_no, message, flag, name)
                else:
                    speak("Invalid command. Please try again.")
            else:
                speak("Contact not found.")
    

        elif "google":
            search_on_google(query)
            
        elif 'date' in query:
            date_info = get_date()
            speak(date_info)
            eel.DisplayMessage(date_info)
        elif 'time' in query:
            time_info = get_time()
            speak(time_info)
            eel.DisplayMessage(time_info)
        elif 'weather' in query:
            city = extract_weather_city(query)
            if city:
                weather_info = get_weather(city)
                speak(weather_info)
                eel.DisplayMessage(weather_info)
            else:
                speak("Please specify a city for the weather information.")
                eel.DisplayMessage("Please specify a city for the weather information.")

        else:
            from engine.features import chatBot
            chatBot(query)
    except:
        print("error")
    
    eel.homepage()         








