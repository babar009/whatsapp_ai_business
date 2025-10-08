from pymongo import MongoClient

def get_db():
    cluster = MongoClient("mongodb+srv://Babar:babar@cocoabakebot.n8zdbxb.mongodb.net/?retryWrites=true&w=majority&appName=CocoaBakeBot")
    db = cluster["CocoaBakeBot"]
    return db
