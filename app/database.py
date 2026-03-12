from pymongo import MongoClient

MONGO_URL = "mongodb://localhost:27017"

client = MongoClient(MONGO_URL)

db = client["adaptive_test_db"]

questions_collection = db["questions"]
sessions_collection = db["user_sessions"]