'''
@ Name  :- Om Amol Ujad
@ Email :- omujad08@gmail.com
@ Topic :- AI-Powered Chatbot     
'''


from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

# Create database
def init_db():
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chat_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT,
            bot_response TEXT,
            timestamp TEXT
        )
    ''')

    conn.commit()
    conn.close()

# Simple chatbot responses
def get_response(message):
    message = message.lower()

    responses = {
        "hello": "Hello! How can I help you?",
        "hi": "Hi! How are you?",
        "what is your name": "I am an AI Chatbot.",
        "bye": "Goodbye! Have a great day!",
        "help": "I can answer basic questions."
    }

    for key in responses:
        if key in message:
            return responses[key]

    return "Sorry, I don't understand that question."

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json['message']
    bot_response = get_response(user_message)

    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO chat_logs (user_message, bot_response, timestamp) VALUES (?, ?, ?)",
        (user_message, bot_response, str(datetime.now()))
    )

    conn.commit()
    conn.close()

    return jsonify({"response": bot_response})

if __name__ == '__main__':
    init_db()
    app.run(debug=True)