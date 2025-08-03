from googletrans import Translator
from chatbot import chatbot_response

translator = Translator()

def translate_text(text, dest_lang='en'):
    return translator.translate(text, dest=dest_lang).text

if __name__ == "__main__":
    user_lang = input("Which language do you want replies in? (e.g., te for Telugu, hi for Hindi): ")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Bot: Goodbye!")
            break

        # Translate to English → Process → Translate back
        input_en = translate_text(user_input, dest_lang='en')
        response_en = chatbot_response(input_en)
        response_translated = translate_text(response_en, dest_lang=user_lang)

        print("Bot:", response_translated)
