from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "✅ WhatsApp AI Business Bot is running successfully on Heroku!"

@app.route("/reply", methods=["POST"])
def reply():
    incoming_msg = request.json.get("message", "")
    return jsonify({"reply": f"You said: {incoming_msg}"})

if __name__ == "__main__":
    app.run(debug=True)