from pymongo import MongoClient
from config.config import MONGO_URI, DB_NAME, EXPENSE_COLLECTION

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
expenses_collection = db[EXPENSE_COLLECTION]

def insert_expense(expense):
    return expenses_collection.insert_one(expense).inserted_id

def get_all_expenses():
    return list(expenses_collection.find())

def filter_expenses(category=None, start_date=None, end_date=None):
    query = {}
    if category:
        query["category"] = category
    if start_date and end_date:
        query["date"] = {"$gte": start_date, "$lte": end_date}
    return list(expenses_collection.find(query))
