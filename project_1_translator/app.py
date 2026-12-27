
import streamlit as st
from translator import translate_text

st.set_page_config(page_title="AI Translator", page_icon="🌍")

st.title("🌍 AI Translator")
st.write("Translate text using LangChain and Ollama.")

languages = ["English", "French", "Arabic", "German", "Spanish", "Italian"]

source_language = st.selectbox("Source language", languages, index=0)
target_language = st.selectbox("Target language", languages, index=1)

text = st.text_area("Enter your text")

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter some text.")
    elif source_language == target_language:
        st.warning("Choose two different languages.")
    else:
        with st.spinner("Translating..."):
            try:
                result = translate_text(text, source_language, target_language)
                st.subheader("Translation")
                st.write(result)
            except Exception as e:
                st.error(f"Translation failed: {e}")
