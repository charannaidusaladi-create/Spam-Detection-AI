import pandas as pd
from sklearn.model_selection import train_test_split

# Load dataset
data = pd.read_csv(
    "dataset/SMSSpamCollection",
    sep="\t",
    header=None,
    names=["label", "message"]
)

# Separate input and output
X = data["message"]
y = data["label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Total messages:", len(data))
print("Training messages:", len(X_train))
print("Testing messages:", len(X_test))
from sklearn.feature_extraction.text import TfidfVectorizer

# Convert text into numerical features
vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    min_df=2
)

# Learn vocabulary from training messages
X_train_tfidf = vectorizer.fit_transform(X_train)

# Convert testing messages using the same vocabulary
X_test_tfidf = vectorizer.transform(X_test)

print("\nTF-IDF Conversion Successful!")

print("Training data shape:", X_train_tfidf.shape)
print("Testing data shape:", X_test_tfidf.shape)
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# Create AI model
model = MultinomialNB()

# Train AI
model.fit(X_train_tfidf, y_train)

print("\nAI Model Training Completed!")

# Predict test messages
y_pred = model.predict(X_test_tfidf)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy * 100, "%")

# Detailed report
print("\nClassification Report:")
print(classification_report(y_test, y_pred))
import joblib
import os

# Ensure models folder exists
os.makedirs("models", exist_ok=True)

# Save trained AI model
joblib.dump(model, "models/spam_model.pkl")

# Save TF-IDF vectorizer
joblib.dump(vectorizer, "models/tfidf_vectorizer.pkl")

print("\nAI Model and Vectorizer Saved Successfully!")
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

# Train Logistic Regression
lr_model = LogisticRegression(max_iter=1000)
lr_model.fit(X_train_tfidf, y_train)

# Make predictions
lr_predictions = lr_model.predict(X_test_tfidf)

# Evaluate
print("\nLOGISTIC REGRESSION RESULTS")
print("Accuracy:", accuracy_score(y_test, lr_predictions) * 100)

print(classification_report(y_test, lr_predictions))

# Save model
joblib.dump(lr_model, "models/logistic_model.pkl")

print("Logistic Regression Model Saved!")
from sklearn.model_selection import GridSearchCV
from sklearn.naive_bayes import MultinomialNB

parameters = {
    "alpha": [0.01, 0.1, 0.5, 1.0, 2.0]
}
from sklearn.metrics import make_scorer, recall_score

spam_recall = make_scorer(
    recall_score,
    pos_label="spam"
)
grid = GridSearchCV(
    MultinomialNB(),
    parameters,
    scoring=spam_recall,
    cv=5
)

grid.fit(X_train_tfidf, y_train)

print("\nBEST PARAMETERS:", grid.best_params_)
print("BEST CROSS-VALIDATION SPAM RECALL:", grid.best_score_)

best_model = grid.best_estimator_

predictions = best_model.predict(X_test_tfidf)

print("\nTUNED MODEL RESULTS")
print(classification_report(y_test, predictions))

joblib.dump(best_model, "models/spam_model.pkl")
print("\nTuned model saved!")