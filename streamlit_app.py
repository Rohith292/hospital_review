import streamlit as st
from pymongo import MongoClient
import pandas as pd

# ------------------ MongoDB Connection ------------------ #
client = MongoClient("mongo_db url")
db = client["hospital_reviews_db"]

# Fetch collections inserted by Spark
df_count = pd.DataFrame(list(db["hospital_platform_count"].find({}, {"_id": 0})))
df_rating = pd.DataFrame(list(db["hospital_avg_rating"].find({}, {"_id": 0})))
df_sent = pd.DataFrame(list(db["hospital_avg_sentiment"].find({}, {"_id": 0})))

st.title("🏥 Healthcare Review Analytics Dashboard")


# ------------------ Display Data ------------------ #
st.subheader("📌 Raw Aggregated Data")
st.write("Total Reviews:")
st.dataframe(df_count)

st.write("Average Rating:")
st.dataframe(df_rating)

st.write("Average Sentiment:")
st.dataframe(df_sent)


# ==================== VISUALS ==================== #

# ----------- Total Reviews ----------- #
st.subheader("📊 Total Reviews by Hospital")
if not df_count.empty:
    st.bar_chart(df_count.set_index("hospital_id")["total_reviews"])
else:
    st.error("⚠️ No data found in hospital_platform_count")


# ----------- Avg Rating ----------- #
st.subheader("⭐ Average Rating by Hospital")
if not df_rating.empty:
    st.bar_chart(df_rating.set_index("hospital_id")["avg_rating"])
else:
    st.error("⚠️ No data found in hospital_avg_rating")


# ----------- Avg Sentiment ----------- #
st.subheader("😊 Average Sentiment by Hospital")
if not df_sent.empty:
    st.bar_chart(df_sent.set_index("hospital_id")["avg_sentiment"])
else:
    st.error("⚠️ No data found in hospital_avg_sentiment")


st.success("🎉 Dashboard Rendered Successfully")
