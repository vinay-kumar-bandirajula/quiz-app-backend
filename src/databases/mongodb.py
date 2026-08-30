import os
from pymongo import MongoClient
from src.constants import DB_MONGO_NAME
from dotenv import load_dotenv
load_dotenv()


username = "mongodb"
password = "password"
# db_connection = MongoClient("mongodb://localhost:27017/rtquizdev?authSource=admin")
# db_connection = MongoClient("mongodb://mongodb:password@172.187.248.232:27018/rtquizdev?authSource=admin")
db_connection = MongoClient(f"mongodb://{username}:{password}@mongo-db:27017/rtquizdev?authSource=admin")
db = db_connection[DB_MONGO_NAME]

def get_db_collection(collection_name):
    collection = db[collection_name]
    return collection
