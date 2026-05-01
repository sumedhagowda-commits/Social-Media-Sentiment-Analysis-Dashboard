import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import sys

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.predict import predict_sentiment

# Create outputs folder
os.makedirs('outputs', exist_ok=True)

# Title
st.title("📊 Social Media Sentiment Analysis Dashboard")

# Input
st.subheader("🔍 Analyze Text")
user_input = st.text_area("Enter text:")

if st.button("Analyze"):
    if user_input.strip():
        result = predict_sentiment(user_input)
        st.success(f"Sentiment: {result}")
    else:
        st.warning("Please enter text")

# Load dataset
df = pd.read_csv('data/social_media_data.csv')

st.subheader("📁 Dataset Preview")
st.write(df.head())

# Sentiment distribution
st.subheader("📊 Sentiment Distribution")

sentiment_counts = df['sentiment'].value_counts()

# Bar chart
fig, ax = plt.subplots()
sns.barplot(x=sentiment_counts.index, y=sentiment_counts.values, ax=ax)
plt.title("Sentiment Distribution")
st.pyplot(fig)

# Save bar chart
fig.savefig("outputs/sentiment_bar_chart.png")
plt.close()

# Pie chart
fig2, ax2 = plt.subplots()
ax2.pie(sentiment_counts.values, labels=sentiment_counts.index, autopct='%1.1f%%')
ax2.axis('equal')
st.pyplot(fig2)

# Save pie chart
fig2.savefig("outputs/sentiment_pie_chart.png")
plt.close()

st.success("✅ Outputs saved in /outputs folder")
