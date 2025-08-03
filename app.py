from flask import Flask, request, jsonify, render_template
from chatbot import chatbot_response
from deep_translator import GoogleTranslator

app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/chat', methods=['POST'])
def chat():
    if request.is_json:
        data = request.get_json()
        user_input = data.get("message", "")
        lang = data.get("lang", "en")

        input_en = GoogleTranslator(source=lang, target='en').translate(user_input)
        response_en = chatbot_response(input_en)
        translated_response = GoogleTranslator(source='en', target=lang).translate(response_en)

        return jsonify({"response": translated_response})
    else:
        return jsonify({"error": "Invalid content type"}), 415

if __name__ == '__main__':
    app.run(debug=True)
