# 🛡️ SpamGuard AI

### AI-Powered SMS Spam Detection System

SpamGuard AI is a Machine Learning application that classifies SMS messages as **Spam** or **Ham (Genuine)** using Natural Language Processing (NLP).

🌐 **Live Demo:** https://sms-spamguard.streamlit.app/

📂 **GitHub Repository:** https://github.com/charannaidusaladi-create/Spam-Detection-AI

---

## ✨ Features

- SMS spam and genuine message classification.
- TF-IDF text feature extraction.
- Multinomial Naive Bayes classification.
- Spam probability estimation.
- Recent message analysis history.
- Responsive, user-friendly interface.
- Online deployment using Streamlit Community Cloud.

## 🧠 Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Scikit-learn | Machine Learning |
| Pandas | Data processing |
| TF-IDF | Text feature extraction |
| Multinomial Naive Bayes | Classification algorithm |
| Streamlit | Web application |
| Joblib | Model serialization |
| Git & GitHub | Version control |

## 📊 Model Performance

The model was evaluated on a held-out test dataset.

| Metric | Spam class |
|---|---:|
| Accuracy | 98% overall |
| Precision | 97% |
| Recall | 91% |
| F1-score | 94% |

The model was tuned using GridSearchCV with spam recall as the optimization metric.

**Note:** These are results from the project's recorded test evaluation, not a guarantee of real-world performance.

## 🖥️ Application Screenshots

Add screenshots to `docs/screenshots/` and display them here.

### Home Page
![SpamGuard AI Home Page](docs/screenshots/home.png)

### Spam Detection Result
![Spam Detection Result](docs/screenshots/spam-result.png)

### Genuine Message Result
![Genuine Message Result](docs/screenshots/ham-result.png)

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/charannaidusaladi-create/Spam-Detection-AI.git
```

### 2. Open the project

```bash
cd Spam-Detection-AI
```

### 3. Create a virtual environment

```bash
python3 -m venv venv
```

### 4. Activate the environment

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

## 📁 Project Structure

```text
Spam-Detection-AI/
│
├── app.py
├── main.py
├── train.py
├── predict.py
├── requirements.txt
│
├── dataset/
│   └── SMSSpamCollection
│
├── models/
│   ├── spam_model.pkl
│   ├── logistic_model.pkl
│   └── tfidf_vectorizer.pkl
│
├── docs/
│   └── screenshots/
│
└── README.md
```

## ⚠️ Model Limitations

- The model was trained on a specific SMS dataset.
- Unseen words, new scam techniques and changing language patterns may affect predictions.
- Spam probability estimates are not guaranteed confidence levels.
- Some genuine messages may be incorrectly classified as spam, and vice versa.
- The model should not be used as the sole basis for security decisions.

Always verify suspicious messages independently. Never share passwords, OTPs or banking details in response to unexpected messages.

## 🚀 Deployment

The application is deployed using Streamlit Community Cloud.

**Live application:** https://sms-spamguard.streamlit.app/

## 🔮 Future Improvements

- Batch SMS classification through CSV uploads.
- Downloadable prediction reports.
- Expanded model evaluation and confusion matrix.
- Improved detection of evolving spam patterns.

## 👨‍💻 Author

**Charan**

GitHub: https://github.com/charannaidusaladi-create

---

*Built as a practical Machine Learning and NLP project.*