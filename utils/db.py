
from pymongo import MongoClient
import os


def get_db():
    MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://Babar:babar@cocoabakebot.n8zdbxb.mongodb.net/?retryWrites=true&w=majority&appName=CocoaBakeBot")
    client = MongoClient(MONGO_URI)
    db = client["whatsapp_ai_business"]
    return db
