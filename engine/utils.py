

import re
import pyttsx3 as p 
import eel

@eel.expose
def speak(text):
    # Initialize the text-to-speech engine
    text = str(text)
    engine = p.init('sapi5')
    engine.setProperty('rate', 150)
    engine.say(text)
    eel.receiverText(text)
    eel.DisplayMessage(text)
    engine.runAndWait()




def remove_words(input_string, words_to_remove):
    # Split the input string into words
    words = input_string.split()

    # Remove unwanted words
    filtered_words = [word for word in words if word.lower() not in words_to_remove]

    # Join the remaining words back into a string
    result_string = ' '.join(filtered_words)

    return result_string

def extract_yt_term(command):
    pattern = r'play\s+(.*?)\s+on\s+youtube'
    match = re.search(pattern, command, re.IGNORECASE)
    return match.group(1) if match else None


