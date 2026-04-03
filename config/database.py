from pymongo import MongoClient

client = MongoClient("mongodb+srv://marlon-zurita:p6ZLUtYYlX56BWiD@cluster-tic.maq7doj.mongodb.net/?appName=cluster-tic")

db = client.db_tweets

collection_name = db["clean_tweets"]