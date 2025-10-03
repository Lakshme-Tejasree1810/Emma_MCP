from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client['healthcare']

def get_db():
    print("db connected")
    return db
