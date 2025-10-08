from flask import Flask, request, jsonify
from utils.db import get_db
from models.client import client_schema

app = Flask(__name__)


@app.route('/')
def home():
    return "WhatsApp AI Business Bot is running 🚀"


@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    message = data.get("message")
    sender = data.get("sender")

    db = get_db()
    collection = db.clients

    if not collection.find_one({"phone": sender}):
        new_client = client_schema("Unknown", sender, "Unassigned")
        collection.insert_one(new_client)

    print(f"Received from {sender}: {message}")
    return jsonify({"reply": "Hello 👋! This is your AI assistant."})


if __name__ == '__main__':
    app.run(debug=True)
