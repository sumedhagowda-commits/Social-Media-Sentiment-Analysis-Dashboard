from src.predict import predict_sentiment

while True:
    text = input("\nEnter a sentence (or type 'exit'): ")

    if text.lower() == 'exit':
        break

    result = predict_sentiment(text)
    print("Predicted Sentiment:", result)