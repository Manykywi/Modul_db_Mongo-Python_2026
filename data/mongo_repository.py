from pymongo import MongoClient


class MongoRepository:

    def __init__(self):
        self.client = MongoClient("mongodb://localhost:27017/")
        self.db = self.client["decision_db"]
        self.collection = self.db["alternatives"]

    def get_all(self):
        return list(self.collection.find())