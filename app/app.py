import streamlit as st
import pickle
import os

# Get project root path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(BASE_DIR, "model", "model.pkl")
vectorizer_path = os.path.join(BASE_DIR, "model", "vectorizer.pkl")

# Load model
model = pickle.load(open(model_path, "rb"))
vectorizer = pickle.load(open(vectorizer_path, "rb"))

st.title("🧠 AI Fake News Detection System")
st.write("This AI model analyzes news articles and predicts whether the news is real or fake using Natural Language Processing.")

news = st.text_area("Enter a news article")

if st.button("Check News"):

    news_vector = vectorizer.transform([news])

    prediction = model.predict(news_vector)
    probability = model.predict_proba(news_vector)

    confidence = max(probability[0]) * 100

    if prediction[0] == 0:
        st.error(f"🚨 Fake News Detected ({confidence:.2f}% confidence)")
    else:
        st.success(f"✅ Real News ({confidence:.2f}% confidence)")