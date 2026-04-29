import streamlit as st
import joblib
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer


# --- MANDATORY NLTK DOWNLOADS ---
# This ensures the app works on your laptop and on the cloud
@st.cache_resource
def download_nltk_resources():
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('punkt_tab')


download_nltk_resources()

ps = PorterStemmer()


# --- PREPROCESSING FUNCTION ---
# Matches exactly what you did in your Amity University project notebook
def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)

    y = []
    for i in text:
        if i.isalnum():
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

    text = y[:]
    y.clear()

    for i in text:
        y.append(ps.stem(i))

    return " ".join(y)


# --- LOAD MODELS ---
# Ensure model.pkl and vectorizer.pkl are in the same folder as this app.py
try:
    tfidf = joblib.load('Vectorizer.pkl')
    model = joblib.load('Nb_model.pkl')
except Exception as e:
    st.error(f"Error loading models: {e}")
    st.stop()

# --- STREAMLIT UI ---
st.set_page_config(page_title="SMS Spam Detector", page_icon="🚫")

# Simple, Clean UI Styling
st.title("📩 SMS Spam Detection System")
st.markdown("Developed for **Minor Project - Amity University Punjab**")
st.write("---")

input_sms = st.text_area("Enter the message you want to check:", height=150)

if st.button('Predict'):
    if input_sms.strip():
        # 1. Preprocess
        transformed_sms = transform_text(input_sms)
        # 2. Vectorize
        vector_input = tfidf.transform([transformed_sms])
        # 3. Predict
        result = model.predict(vector_input)[0]

        # 4. Display result
        st.write("---")
        if result == 1:
            st.error("### 🚨 This is SPAM")
        else:
            st.success("### ✅ This is NOT SPAM (Ham)")
    else:
        st.warning("Please enter a message first!")

# Sidebar info
st.sidebar.header("Project Details")
st.sidebar.write("**Model:** Voting Classifier")
st.sidebar.write("**Accuracy:** Check your notebook for exact %")