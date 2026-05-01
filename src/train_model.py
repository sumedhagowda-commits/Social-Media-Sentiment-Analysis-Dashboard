import pandas as pd
import pickle
import os
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

from preprocess import clean_text

# Load dataset
df = pd.read_csv('data/social_media_data.csv')

# Clean text
df['cleaned'] = df['text'].apply(clean_text)

# Features and labels
X = df['cleaned']
y = df['sentiment']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Pipeline
pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(ngram_range=(1,2))),
    ('model', LogisticRegression(max_iter=200))
])

# Train
pipeline.fit(X_train, y_train)

# Predict
y_pred = pipeline.predict(X_test)

# Evaluation
print("\nClassification Report:\n")
report = classification_report(y_test, y_pred)
print(report)

# Create folders
os.makedirs('models', exist_ok=True)
os.makedirs('outputs', exist_ok=True)

# Save model
pickle.dump(pipeline, open('models/sentiment_model.pkl', 'wb'))

# Save classification report
with open('outputs/classification_report.txt', 'w') as f:
    f.write(report)

# Confusion Matrix
cm = confusion_matrix(y_test, y_pred)

plt.figure()
sns.heatmap(cm, annot=True, fmt='d')
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")

plt.savefig("outputs/confusion_matrix.png")
plt.close()

print("\n✅ Model and outputs saved successfully!")