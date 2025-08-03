import speech_recognition as sr
from gtts import gTTS
import os
from googletrans import Translator
from chatbot import chatbot_response

recognizer = sr.Recognizer()
translator = Translator()

def listen():
    with sr.Microphone() as source:
        print("🎤 Speak now...")
        audio = recognizer.listen(source)
        try:
            return recognizer.recognize_google(audio)
        except:
            return "Sorry, I couldn't understand."

def speak(text, lang='en'):
    tts = gTTS(text=text, lang=lang)
    tts.save("response.mp3")
    os.system("start response.mp3") 

def translate(text, dest_lang='en'):
    return translator.translate(text, dest=dest_lang).text

if __name__ == "__main__":
    lang_code = input("Reply language? (en/te/hi): ")

    while True:
        print("Say something or say 'quit' to exit:")
        user_input = listen()
        print("You:", user_input)

        if "quit" in user_input.lower():
            break

        user_input_en = translate(user_input, 'en')
        bot_response_en = chatbot_response(user_input_en)
        bot_response = translate(bot_response_en, lang_code)

        print("Bot:", bot_response)
        speak(bot_response, lang=lang_code)
