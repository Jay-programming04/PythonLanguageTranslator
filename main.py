# Python Language Translator

# Import Libraries
import requests         # Sends the HTTPS request to an API
from gtts import gTTS   # (Google Text to Speech) Convert text into speech
import os               # Use to access system files

def translate(text,l_code):
    url = f"https://api.mymemory.translated.net/get?q={text}&langpair=en|{l_code}" # Setting the URL
    response = requests.get(url)    # Sending the HTTPS request to MyMemoryAPI (i.e. API calling).
    result = response.json()        # Extracting JSON Database

    transTxt = result["responseData"]["translatedText"]     # Extracting translated text from JSON Dataset
    return transTxt

def text_to_speech(text,lang_code):
    txtInSpeech = gTTS(text,lang=lang_code)     # Coverting Translated text into speech
    txtInSpeech.save("output.mp3")              # Saving the sound into our system in .mp3 format
    os.system("output.mp3")                     # Playing the speech create by Google text to speech lib


# Taking input text
userTxt = input("Enter your text: ")

# Asking to choose the desired language to translate
print("\t--- Option: ---")
print("Hindi : hi")
print("Marathi : mr")
print("Telugu : te")
print("Tamil : ta")
print("Gujrati : gu")
print("Bengali : bn")
langCode = input("Enter your language code: ")

# translating text to desired landguage text
translatedTxt = translate(userTxt,langCode)
print("Translated Text:",translatedTxt)

# converting translated text into speech
text_to_speech(translatedTxt,langCode)