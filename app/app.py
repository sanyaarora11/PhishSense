import streamlit as st
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

model = joblib.load(BASE_DIR / "models" / "random_forest_model.pkl")
vectorizer = joblib.load(BASE_DIR / "models" / "tfidf_vectorizer.pkl")

suspicious_keywords = [
    "verify",
    "login",
    "password",
    "account",
    "urgent",
    "click",
    "bank",
    "invoice",
    "confirm",
    "security",
    "payment",
    "limited",
    "suspended",
    "update",
    "reset"
]

st.title("🛡️ PhishSense")
st.write("AI-Powered Phishing Email Detection System")

email_text = st.text_area(
    "📧 Paste the email below:",
    height=250,
    placeholder="Paste the complete email here..."
)

if st.button("🔍 Analyze Email"):

    if email_text.strip() == "":
        st.warning("Please enter an email first.")

    else:
        email_vector = vectorizer.transform([email_text])

        prediction = model.predict(email_vector)

        probability = model.predict_proba(email_vector)
        confidence = probability[0][prediction[0]] * 100

        email_lower = email_text.lower()

        found_keywords = []

        for word in suspicious_keywords:
            if word in email_lower:
              found_keywords.append(word)

        if prediction[0] == 1:
          st.error("🚨 Phishing Email Detected!")
          st.metric("Model Confidence", f"{confidence:.2f}%")
          st.metric("Email Risk", "🔴 High")
        else:
          st.success("✅ Legitimate Email")
          st.metric("Model Confidence", f"{confidence:.2f}%")
          st.metric("Email Risk", "🟢 Low")

        if found_keywords:
          st.subheader("⚠ Suspicious Indicators Found")

          for word in found_keywords:
             st.write(f"✓ {word}")