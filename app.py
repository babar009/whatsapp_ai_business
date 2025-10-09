from flask import Flask, request, jsonify

app = Flask(__name__)


@app.route('/reply', methods=['POST'])
def reply():
    try:
        # Try to get JSON if available
        data = request.get_json(silent=True)
        if not data:
            # Fallback: get form data
            data = request.form.to_dict() or {'message': request.data.decode('utf-8')}

        user_message = data.get('message', '').lower()

        # Basic logic for now
        if 'hi' in user_message or 'hello' in user_message:
            reply_text = "Hello 👋! How can I help you today?"
        else:
            reply_text = "Got it! Please tell me more 🙂"

        return jsonify({'reply': reply_text}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/', methods=['GET'])
def home():
    return "WhatsApp AI Business Bot is running 🚀"
