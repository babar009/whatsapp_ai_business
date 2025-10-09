from utils.db import get_db

db = get_db()

def handle_incoming_message(sender, message):
    collection = db["messages"]

    # Save the message to MongoDB
    collection.insert_one({
        "sender": sender,
        "message": message
    })

    # Simple logic for now (can expand later)
    if "hi" in message.lower():
        reply = "Hello 👋! How can I help you today?"
    elif "menu" in message.lower():
        reply = "Here’s our menu: \n1️⃣ Cakes\n2️⃣ Cupcakes\n3️⃣ Brownies"
    else:
        reply = "Thanks for your message! We'll get back to you soon."

    return reply
