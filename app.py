
import streamlit as st
import joblib

# Load AI model
model = joblib.load("models/spam_model.pkl")
vectorizer = joblib.load("models/tfidf_vectorizer.pkl")

st.set_page_config(
    page_title="SpamGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# Initialize session history
if "history" not in st.session_state:
    st.session_state.history = []

# Clear message callback
def clear_message():
    st.session_state["message_input"] = ""

# Custom styling
st.markdown("""
<style>
.stApp {
    background: #111111;
    color: #F5F1E8;
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}
/* Mobile-friendly layout */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem !important;
    }

    h1 {
        font-size: 1.8rem !important;
    }

    h2 {
        font-size: 1.4rem !important;
    }

    div.stButton > button {
        width: 100%;
        min-height: 45px;
        font-size: 14px;
    }

    textarea {
        font-size: 16px !important;
    }
}
/* Premium header */
.hero {
    background: linear-gradient(135deg, #171717, #29251D);
    padding: 35px;
    border-radius: 18px;
    border: 1px solid #B99A5B;
    margin-bottom: 25px;
}

.hero h1 {
    color: #E8D7AD;
    font-size: 38px;
    margin: 0;
}

.hero p {
    color: #D6D0C3;
    margin-bottom: 0;
}

/* Message input */
.stTextArea label {
    font-weight: 800 !important;
    color: #E8D7AD !important;
}

.stTextArea textarea {
    background: #F5F1E8 !important;
    color: #171717 !important;
    border: 1px solid #B99A5B !important;
    border-radius: 10px !important;
}

/* Buttons */
div.stButton > button {
    background: #B99A5B;
    color: #111111;
    border: 1px solid #B99A5B;
    border-radius: 10px;
    height: 48px;
    font-weight: bold;
}

div.stButton > button:hover {
    background: #D6B875;
    color: #111111;
    border: 1px solid #D6B875;
}

/* Headings */
.stApp h2,
.stApp h3 {
    color: #E8D7AD;
}

/* Divider */
hr {
    border-color: #665638;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="hero">
    <h1>🛡️ SpamGuard AI</h1>
    <p>Stay safe. Detect suspicious messages instantly.</p>
</div>
""", unsafe_allow_html=True)

# Message Analysis
st.subheader("🔍 Check Your Message")

st.write(
    "Paste your SMS message below to check "
    "whether it is genuine or suspicious."
)

message = st.text_area(
    "Your message",
    height=160,
    placeholder="Paste your SMS message here...",
    key="message_input"
)

# Analyze and Clear buttons
col1, col2 = st.columns(2)

with col1:
    analyze = st.button(
        "🔍 Analyze Message",
        use_container_width=True
    )

with col2:
    st.button(
        "✖ Clear Message",
        use_container_width=True,
        on_click=clear_message
    )

# Prediction
if analyze:

    if message.strip():

        message_vector = vectorizer.transform([message])

        prediction = model.predict(message_vector)[0]
        probabilities = model.predict_proba(message_vector)[0]

        spam_index = list(model.classes_).index("spam")
        ham_index = list(model.classes_).index("ham")

        spam_probability = probabilities[spam_index] * 100
        ham_probability = probabilities[ham_index] * 100

        # Save recent analysis
        st.session_state.history.insert(0, {
            "message": message,
            "result": prediction.upper(),
            "spam_probability": round(spam_probability, 2)
        })

        # Keep only latest 5 checks
        st.session_state.history = st.session_state.history[:5]

        # Results
        st.divider()
        st.subheader("📊 Your Results")

        col1, col2 = st.columns(2)

        col1.metric(
            "Genuine Message",
            f"{ham_probability:.2f}%"
        )

        col2.metric(
            "Spam Message",
            f"{spam_probability:.2f}%"
        )

        if prediction == "spam":

            st.error(
                "🚨 SPAM DETECTED!\n\n"
                "This message looks suspicious. Avoid clicking links "
                "or sharing personal information."
            )

        else:

            st.success(
                "✅ GENUINE MESSAGE!\n\n"
                "This message was classified as normal. "
                "Always be careful with unexpected links and requests."
            )

        st.write("Spam probability")
        st.progress(int(spam_probability))

        st.caption(
            "AI predictions are estimates, not guarantees. "
            "Always verify suspicious messages independently."
        )

    else:
        st.warning("Please enter a message first.")

# Recent Message History
st.divider()
st.subheader("🕘 Recent Checks")

if st.session_state.history:

    for i, item in enumerate(st.session_state.history):

        result_label = (
            "🚨 Suspicious"
            if item["result"] == "SPAM"
            else "✓ Genuine"
        )

        with st.expander(f"{result_label} — Check {i + 1}"):

            st.write("**Message:**")
            st.write(item["message"])

            st.write("**Result:**", item["result"])

            st.write(
                "**Spam probability:**",
                f"{item['spam_probability']:.2f}%"
            )

else:
    st.info("Your recent message checks will appear here.")

# Premium Footer
st.markdown("""
<div style="
    text-align:center;
    padding:25px 10px;
    margin-top:30px;
    border-top:1px solid #665638;
">
    <h4 style="color:#E8D7AD; margin-bottom:8px;">
        🛡️ SpamGuard AI
    </h4>
    <p style="color:#B8B0A0; font-size:13px;">
        Smart Protection. Safer Messaging.
    </p>
    <p style="color:#777777; font-size:11px;">
        © 2026 SpamGuard AI. All rights reserved.
    </p>
</div>
""", unsafe_allow_html=True)
