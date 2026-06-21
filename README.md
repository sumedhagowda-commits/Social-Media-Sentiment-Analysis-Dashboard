# 📊 Social Media Sentiment Analysis Dashboard

## 🚀 Overview

The **Social Media Sentiment Analysis Dashboard** is an end-to-end Machine Learning project that analyzes user-generated text (tweets, comments, reviews) and classifies it into **Positive**, **Negative**, or **Neutral** sentiment.

This project simulates a real-world social media analytics system using **synthetic/public data**, making it ideal for students without access to production APIs.

---

## 🎯 Problem Statement

Organizations receive thousands of customer comments daily across platforms like Twitter, Instagram, and review sites. Manually analyzing this feedback is inefficient and time-consuming.

This project automates:

* Customer sentiment detection
* Brand perception analysis
* Feedback classification
* Insight generation through dashboards

---

## 💼 Industry Relevance

Sentiment Analysis is widely used by:

* 🛒 E-commerce (Amazon, Flipkart) → Product reviews
* 🍔 Food Apps (Zomato, Swiggy) → Customer experience
* 🎬 Streaming (Netflix) → Content feedback
* 🏦 Banks → Complaint analysis
* 🗳️ Political campaigns → Public opinion tracking

---

## ⚙️ Tech Stack

### 👨‍💻 Programming

* Python

### 📊 Data Processing

* Pandas
* NumPy

### 🧠 NLP & Machine Learning

* NLTK (Text Cleaning & Stopwords)
* TF-IDF Vectorization
* Logistic Regression

### 📈 Visualization

* Matplotlib
* Seaborn

### 🌐 Dashboard

* Streamlit

---

## 🏗️ Project Architecture

```
Raw Text Data (CSV)
        ↓
Text Cleaning (Regex, Stopwords Removal)
        ↓
Feature Extraction (TF-IDF)
        ↓
Machine Learning Model (Logistic Regression)
        ↓
Prediction Engine
        ↓
Streamlit Dashboard
        ↓
Visual Insights (Charts + Reports)
```

---

## 📁 Folder Structure

```
Social-Media-Sentiment-Analysis-Dashboard/
│
├── data/
│   └── social_media_data.csv
│
├── src/
│   ├── __init__.py
│   ├── preprocess.py
│   ├── train_model.py
│   └── predict.py
│
├── app/
│   └── streamlit_app.py
│
├── models/
│   └── sentiment_model.pkl
│
├── outputs/
│   ├── confusion_matrix.png
│   ├── classification_report.txt
│   ├── sentiment_bar_chart.png
│   └── sentiment_pie_chart.png
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/Social-Media-Sentiment-Analysis-Dashboard.git
cd Social-Media-Sentiment-Analysis-Dashboard
```

---

### 2️⃣ Create Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📥 Import TweetClaw Exports

[TweetClaw](https://github.com/Xquik-dev/tweetclaw) can collect reviewed
X/Twitter posts for campaign or brand monitoring. Use the helper script to
convert a TweetClaw JSON, JSONL, or CSV export into the `text,sentiment` CSV
format used by this project:

```bash
python scripts/tweetclaw_to_social_media_csv.py examples/tweetclaw-export.json data/social_media_data.csv
```

Then train the model again:

```bash
python src/train_model.py
```

The converter reads common text fields such as `text`, `tweet_text`,
`full_text`, `content`, and `message`. It keeps rows that include `positive`,
`neutral`, or `negative` labels and skips unlabeled rows unless you pass
`--default-sentiment`.

---

## ▶️ How to Run the Project

### 🔹 Step 1: Train the Model

```bash
python src/train_model.py
```

✔ Generates:

* Trained model (`models/`)
* Confusion matrix (`outputs/`)
* Classification report (`outputs/`)

---

### 🔹 Step 2: Test Predictions

```bash
python main.py
```

Example:

```
Input: I love this app
Output: positive
```

---

### 🔹 Step 3: Launch Dashboard

```bash
streamlit run app/streamlit_app.py
```

---

## 📊 Dashboard Features

* 🔍 Real-time sentiment prediction
* 📁 Dataset preview
* 📊 Bar chart (sentiment distribution)
* 🥧 Pie chart (sentiment share)
* 📁 Automatic output saving

---

## 📈 Results

### 📊 Confusion Matrix

![Confusion Matrix](outputs/confusion_matrix.png)

---

### 📊 Sentiment Distribution

![Bar Chart](outputs/sentiment_bar_chart.png)

---

### 🥧 Sentiment Share

![Pie Chart](outputs/sentiment_pie_chart.png)

---

## 🧪 Sample Predictions

| Input Text            | Predicted Sentiment |
| --------------------- | ------------------- |
| I love this app       | Positive            |
| Worst experience ever | Negative            |
| It is okay            | Neutral             |

---

## 🧠 Learning Outcomes

* Natural Language Processing (NLP)
* Text preprocessing techniques
* TF-IDF feature extraction
* Machine Learning model training
* Model evaluation (confusion matrix, reports)
* Building interactive dashboards using Streamlit
* End-to-end ML project deployment

---

## 🔮 Future Improvements

* 🔥 Use real-world datasets (Twitter/Kaggle)
* 🔥 Add WordCloud visualization
* 🔥 Deploy on Streamlit Cloud
* 🔥 Integrate live APIs
* 🔥 Upgrade to Deep Learning (BERT)

---
## 📌 Tags

`Machine Learning` `NLP` `Sentiment Analysis` `Streamlit` `Python` `Data Science` `Portfolio Project`

---
