import os

MONGO_URI = os.getenv("MONGO_URI", "mongodb+srv://Babar:babar@cocoabakebot.n8zdbxb.mongodb.net/?retryWrites=true&w=majority&appName=CocoaBakeBot")
SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")
