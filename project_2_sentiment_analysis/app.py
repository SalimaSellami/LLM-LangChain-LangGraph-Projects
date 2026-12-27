
import streamlit as st
from sentiment import analyze_sentiment

st.set_page_config(
    page_title="Sentiment Analysis",
    page_icon="📊"
)

st.title("📊 AI Sentiment Analysis")
st.write("Analyze the sentiment of any text using LangChain and Ollama.")

text = st.text_area(
    "Enter your text",
    placeholder="Write a review, comment, or opinion..."
)

if st.button("Analyze Sentiment"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        with st.spinner("Analyzing sentiment..."):
            try:
                result = analyze_sentiment(text)
                st.subheader("Analysis Result")
                st.write(result)
            except Exception as e:
                st.error(f"Analysis failed: {e}")
