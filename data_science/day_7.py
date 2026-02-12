import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import TfidfVectorizer
import streamlit as st

# Load & train model
@st.cache_data  # cache so it doesn't retrain every time
def load_model():
    df = pd.read_csv("youtube_comment.csv")
    model = Pipeline([
        ('tfidf', TfidfVectorizer()),
        ('clf', LogisticRegression())
    ])
    model.fit(df['comment'], df['label'])
    return model

model = load_model()

# App UI
st.title("YouTube Comment Classifier")
st.write("Classify your comment as toxic or supportive")

user_input = st.text_area("Enter the YouTube comment")

if user_input:  # Only run prediction if user typed something
    prediction = model.predict([user_input])[0]
    
    if prediction == "toxic":
        st.error("⚠️ This comment is likely **toxic**")
    else:
        st.success("✅ This comment is likely **supportive**")
