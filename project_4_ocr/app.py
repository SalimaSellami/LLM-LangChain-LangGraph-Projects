
import streamlit as st
from ocr import extract_text, analyze_text

st.set_page_config(
    page_title="AI OCR Assistant",
    page_icon="📄"
)

st.title("📄 AI OCR Assistant")
st.write("Extract and analyze text from images using OCR and LangChain.")

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:
    st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)

    if st.button("Extract and Analyze"):
        try:
            with st.spinner("Extracting text..."):
                extracted_text = extract_text(uploaded_file)

            st.subheader("Extracted Text")

            if not extracted_text:
                st.warning("No text was detected in this image.")
            else:
                st.text_area(
                    "OCR Result",
                    value=extracted_text,
                    height=200
                )

                with st.spinner("Analyzing text with AI..."):
                    summary = analyze_text(extracted_text)

                st.subheader("AI Summary")
                st.write(summary)

        except Exception as e:
            st.error(f"Processing failed: {e}")
