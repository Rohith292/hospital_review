from pymongo import MongoClient

client = MongoClient("mongo_db url")
db = client["healthcare_reviews"]
rev = db["reviews"]

print("1) Total hospital count:", len(rev.distinct("hospital_id")))
print("2) Total review count:", rev.count_documents({}))
print("3) Average rating:", rev.aggregate([{"$group": {"_id": None, "avg": {"$avg": "$rating"}}}]))
print("4) Hospital-wise rating:", list(rev.aggregate([{"$group": {"_id": "$hospital_id", "avg": {"$avg": "$rating"}}}])))
print("5) Hospital-wise review count:", list(rev.aggregate([{"$group": {"_id": "$hospital_id", "total": {"$sum": 1}}}])))
print("6) Department distribution:", list(rev.aggregate([{"$group": {"_id": "$department", "total": {"$sum": 1}}}])))
print("7) Positive sentiment count:", rev.count_documents({"sentiment_label": 1}))
print("8) Negative sentiment count:", rev.count_documents({"sentiment_label": -1}))
print("9) Neutral sentiment count:", rev.count_documents({"sentiment_label": 0}))
print("10) Highest rated hospital:", list(rev.aggregate([{"$group": {"_id": "$hospital_id", "avg": {"$avg": "$rating"}}}, {"$sort": {"avg": -1}}, {"$limit": 1}])))
print("11) Lowest rated hospital:", list(rev.aggregate([{"$group": {"_id": "$hospital_id", "avg": {"$avg": "$rating"}}}, {"$sort": {"avg": 1}}, {"$limit": 1}])))
print("12) Highest positive dept:", list(rev.aggregate([{"$group": {"_id": "$department", "avg": {"$avg": "$sentiment_label"}}}, {"$sort": {"avg": -1}}, {"$limit": 1}])))
print("13) Most complaints (negative sentiment):", list(rev.aggregate([{"$match": {"sentiment_label": -1}}, {"$group": {"_id": "$department", "total": {"$sum": 1}}}, {"$sort": {"total": -1}}, {"$limit": 1}])))
print("14) Latest reviews:", list(rev.find().sort("ts", -1).limit(5)))
print("15) Keyword search 'hospital':", list(rev.find({"review_text": {"$regex": "hospital"}}).limit(5)))
