
import joblib

# Load trained model
model = joblib.load("models/spam_model.pkl")

# Load TF-IDF vectorizer
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

print("Spam Detection AI is ready!")

while True:
    message = input("\nEnter a message (or type exit): ")

    if message.lower() == "exit":
        print("Goodbye!")
        break

    # Convert message into numerical features
    message_vector = vectorizer.transform([message])

    # Predict
    prediction = model.predict(message_vector)[0]

    # Calculate probabilities
    probabilities = model.predict_proba(message_vector)[0]

    print("\nPrediction:", prediction.upper())
    print("Ham probability:", round(probabilities[0] * 100, 2), "%")
    print("Spam probability:", round(probabilities[1] * 100, 2), "%")

    print("-" * 35)
