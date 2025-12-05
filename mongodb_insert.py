from pymongo import MongoClient
import pandas as pd

df = pd.read_csv("./data/processed/health_reviews_processed.csv", names=[
    "id", "hospital_id", "department", "rating", "sentiment_label", "review_text", "ts"
])

client = MongoClient("mongodb_url")
db = client["healthcare_reviews"]

collection = db["reviews"]
collection.delete_many({})
collection.insert_many(df.to_dict("records"))

print("✔ Data Inserted into MongoDB Successfully")
