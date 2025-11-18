import os
import shlex

import re
import subprocess
import time
from bs4 import BeautifulSoup
import eel
import webbrowser
import sqlite3
from datetime import datetime
import requests
import wikipedia


import pyautogui
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from hugchat import hugchat


import pywhatkit as kit

from engine.utils import extract_yt_term, remove_words,speak

con = sqlite3.connect("assistant.db")
cursor = con.cursor()


@eel.expose
def greet_me():
   speak("hey i am your virtual assistant   How can i assist you")
   


 # Code to open applications or websites based on query
@eel.expose
def openCommand(query):
    query = query.replace("open", "")
    query.lower()

    app_name = query.strip()

    if app_name != "":

        try:
            cursor.execute(
                'SELECT path FROM sys_command WHERE name IN (?)', (app_name,))
            results = cursor.fetchall()

            if len(results) != 0:
                speak("Opening "+query)
                os.startfile(results[0][0])

            elif len(results) == 0: 
                cursor.execute(
                'SELECT url FROM web_command WHERE name IN (?)', (app_name,))
                results = cursor.fetchall()
                
                if len(results) != 0:
                    speak("Opening "+query)
                    webbrowser.open(results[0][0])

                else:
                    speak("Opening "+query)
                    try:
                        os.system('start '+query)
                    except:
                        speak("not found")
        except:
            speak("some thing went wrong")

       

@eel.expose
def playYoutube(query):
    search_term = extract_yt_term(query)
    if search_term:
        speak("Playing " + search_term + " on YouTube")
        kit.playonyt(search_term)
    else:
        speak("Could not find a YouTube search term in the command")



# Code to find contact from database
@eel.expose
def findContact(query):
    
    words_to_remove = ['make', 'a', 'to', 'phone', 'call', 'send', 'message', 'wahtsapp', 'video']
    query = remove_words(query, words_to_remove)

    try:
        query = query.strip().lower()
        cursor.execute("SELECT mobile_no FROM contacts WHERE LOWER(name) LIKE ? OR LOWER(name) LIKE ?", ('%' + query + '%', query + '%'))
        results = cursor.fetchall()
        print(results[0][0])
        mobile_number_str = str(results[0][0])

        if not mobile_number_str.startswith('+91'):
            mobile_number_str = '+91' + mobile_number_str

        return mobile_number_str, query
    except:
        speak('not exist in contacts')
        return 0, 0

# Code to send WhatsApp message 
@eel.expose
def whatsApp(mobile_no, message, flag, name):

        if flag == 'message':
            target_tab = 12
            command_message = "message send successfully to "+name

        elif flag == 'call':
            target_tab = 7
            message = ''
            command_message= "calling to "+name

        else:
            target_tab = 6
            message = ''
            command_message = "staring video call with "+name
        


         # Encode the message for URL
        encoded_message = shlex.quote(message)
        print(encoded_message)
        # Construct the URL
        whatsapp_url = f"whatsapp://send?phone={mobile_no}&text={encoded_message}"

        # Construct the full command
        full_command = f'start "" "{whatsapp_url}"'

        # Open WhatsApp with the constructed URL using cmd.exe
        subprocess.run(full_command, shell=True)
        time.sleep(5)
        subprocess.run(full_command, shell=True)
    
        pyautogui.hotkey('ctrl', 'f')

        for i in range(1, target_tab):
            pyautogui.hotkey('tab')

        pyautogui.hotkey('enter')
        speak(command_message)

# Code for web automation using selenium
('''@eel.expose
def MyWebAutomation():
    def __init__(self):
        # Use ChromeDriverManager to automatically handle the ChromeDriver installation
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

    def navigate(self, url):
        self.driver.get(url)

    def get_info(self, query):
        try:
            # Wait for the search input to be present and then find it
            search = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//*[@id="searchInput"]'))
            )
            search.send_keys(query)
            search.send_keys(Keys.RETURN)

        except Exception as e:
            print(f"An error occurred: {e}")

    def keep_open(self):
        # Keep the browser open by waiting for user input before closing
        input("Press Enter to close the browser...")

    def close(self):
        self.driver.quit()''')

@eel.expose
def search_on_google(query):
    try:
        print(f"Searching for: {query}")
        kit.search(query)
        print("Search executed successfully")

        # Fetch a brief summary about the query
        summary = fetch_summary(query)
        if summary:
            print(summary)
            speak(summary)
        else:
            print(f"I couldn't find a brief summary about {query}")
            speak(f"I couldn't find a brief summary about {query}")

    except Exception as e:
        print(f"An error occurred: {e}")
        print(f"An error occurred while searching for {query}")

# Code to extract and return a brief summary
def fetch_summary(query):
    try:
        # Use the Wikipedia API to get the summary
        summary = wikipedia.summary(query, sentences=2)
        return summary

    except wikipedia.exceptions.DisambiguationError as e:
        print(f"Disambiguation error: {e.options}")
        return None

    except wikipedia.exceptions.PageError:
        print(f"Page not found for {query}")
        return None

    except Exception as e:
        print(f"An error occurred while fetching summary: {e}")
        return None


    
@eel.expose
def get_date():
    today = datetime.today().strftime('%Y-%m-%d')
    return f"Today's date is {today}"

def get_time():
    now = datetime.now().strftime('%H:%M:%S')
    return f"The current time is {now}"

import requests

# Code to process and return weather information
def get_weather(city):
    
    complete_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=0899636e353fb0538632395f88d40c75"
    
    try:
        response = requests.get(complete_url)
        data = response.json()
        
        if data.get("cod") != "404":
            if "main" in data and "weather" in data:
                main = data["main"]
                weather = data["weather"][0]
                temperature = main["temp"]
                pressure = main["pressure"]
                humidity = main["humidity"]
                weather_description = weather["description"]
                return f"The weather in {city} is currently {weather_description} with a temperature of {temperature}K, pressure of {pressure} hPa, and humidity of {humidity}%."
            else:
                return "Weather information is not available for the specified city."
        else:
            return "City not found. Please check the city name and try again."
    
    except Exception as e:
        return f"An error occurred: {e}"


def extract_weather_city(command):
    pattern = r'weather in ([a-zA-Z\s]+)'
    match = re.search(pattern, command, re.IGNORECASE)
    return match.group(1) if match else None


# chat bot 
def chatBot(query):
    user_input = query.lower()
    chatbot = hugchat.ChatBot(cookie_path="engine\cookies.json")
    id = chatbot.new_conversation()
    chatbot.change_conversation(id)
    response =  chatbot.chat(user_input)
    print(response)
    speak(response)
    return response











        