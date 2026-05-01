import pickle
from src.preprocess import clean_text

model = pickle.load(open('models/sentiment_model.pkl', 'rb'))

def predict_sentiment(text):
    cleaned = clean_text(text)
    prediction = model.predict([cleaned])[0]
    return prediction