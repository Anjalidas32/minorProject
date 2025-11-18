from datetime import datetime
from bs4 import BeautifulSoup
import requests
import re
import pywhatkit as kit



('''def get_weather(city):
    
   
    complete_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid=0899636e353fb0538632395f88d40c75"
    try:
        response = requests.get(complete_url)
        data = response.json()

        # Print the entire data for debugging
        print("API Response:", data)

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
    return match.group(1).strip() if match else None


city = extract_weather_city("What is the weather in New York?")
print("Extracted City:", city)  # Should print "New York"

weather_info = get_weather("patna")
print(weather_info)
 ''')

('''def search_on_google(query):
    try:
        print(f"Searching for: {query}")
        kit.search(query)
        print("Search executed successfully")

        # Fetch a brief summary about the query
        summary = fetch_summary(query)
        if summary:
            print(summary)
        else:
            print(f"I couldn't find a brief summary about {query}")

    except Exception as e:
        print(f"An error occurred: {e}")
        print(f"An error occurred while searching for {query}")

def fetch_summary(query):
    try:
        # Search on Wikipedia
        wikipedia_url = f"https://en.wikipedia.org/wiki/{query.replace(' ', '_')}"
        response = requests.get(wikipedia_url)

        if response.status_code == 200:
            soup = BeautifulSoup(response.content, "html.parser")
            paragraphs = soup.find_all('p')
            if paragraphs:
                # Get the first non-empty paragraph
                for para in paragraphs:
                    text = para.text.strip()
                    if text and not text.startswith('This article is about'):
                        return text
        else:
            print(f"Failed to fetch the Wikipedia page. Status code: {response.status_code}")
        return None

    except Exception as e:
        print(f"An error occurred while fetching summary: {e}")
        return None

# Test the function
search_on_google("solar system")''')


    



    