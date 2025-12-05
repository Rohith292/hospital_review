import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lower, avg, count, trim, when
from pymongo import MongoClient

# ---------------- CREATE OUTPUT DIRECTORY ---------------- #
output_path = "./data/processed"
os.makedirs(output_path, exist_ok=True)

# ---------------- SPARK SESSION ---------------- #
spark = SparkSession.builder \
    .appName("Healthcare Review Analysis") \
    .getOrCreate()

print("\n✔ Spark Session Started")

# ---------------- LOAD DATA ---------------- #
df = spark.read.csv("./data/raw/hospital_reviews.csv", header=True, inferSchema=True)
print("✔ Loaded Raw Dataset")

# ---------------- BASIC CLEANING ---------------- #
df = df.withColumn("review_text", trim(lower(col("review_text"))))
df = df.dropna(subset=["review_text", "rating", "sentiment_label"])
print("✔ Cleaning Completed")

# ---------------- SENTIMENT MAPPING ---------------- #
df = df.withColumn(
    "sentiment_value",
    when(col("sentiment_label") == "pos", 1)
    .when(col("sentiment_label") == "neutral", 0)
    .when(col("sentiment_label") == "neg", -1)
    .otherwise(0)
)
print("✔ Sentiment Labels Converted to Numeric Values")

# ---------------- AGGREGATIONS ---------------- #
platform_count = df.groupBy("hospital_id").agg(
    count("*").alias("total_reviews")
)

avg_rating = df.groupBy("hospital_id").agg(
    avg(col("rating").cast("double")).alias("avg_rating")
)

avg_sentiment = df.groupBy("hospital_id").agg(
    avg("sentiment_value").alias("avg_sentiment")
)

print("✔ Spark Aggregations Completed")

# ---------------- EXPORT CLEAN DATA ---------------- #
processed_csv = f"{output_path}/health_reviews_processed.csv"
df.toPandas().to_csv(processed_csv, index=False)
print(f"✔ Processed Data Exported: {processed_csv}")

# ---------------- MONGODB UPDATE ---------------- #
client = MongoClient("mongo_db url")
db = client["hospital_reviews_db"]

# Clean old collections
db["hospital_platform_count"].delete_many({})
db["hospital_avg_rating"].delete_many({})
db["hospital_avg_sentiment"].delete_many({})

# Insert new data
db["hospital_platform_count"].insert_many(platform_count.toPandas().to_dict("records"))
db["hospital_avg_rating"].insert_many(avg_rating.toPandas().to_dict("records"))
db["hospital_avg_sentiment"].insert_many(avg_sentiment.toPandas().to_dict("records"))

print("✔ MongoDB Updated Successfully")

spark.stop()
print("✔ Spark Session Closed")
print("\n🎉 JOB COMPLETED SUCCESSFULLY 🎉")
