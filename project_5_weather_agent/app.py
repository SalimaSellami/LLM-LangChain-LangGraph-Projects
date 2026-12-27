
import streamlit as st
from graph import weather_graph

st.set_page_config(
    page_title="AI Weather Assistant",
    page_icon="🌤️",
    layout="centered"
)

st.title("🌤️ AI Weather Assistant")

st.write(
    "Ask questions about the weather in any city. "
    "Our AI assistant will retrieve and explain the weather conditions."
)

question = st.text_input(
    "Enter your weather question",
    placeholder="What is the weather in Tunis?"
)

if st.button("Get Weather"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        try:
            with st.spinner("AI assistant is processing your question..."):
                result = weather_graph.invoke({
                    "question": question,
                    "city": "",
                    "weather_data": {},
                    "answer": "",
                    "error": ""
                })

            if result.get("error"):
                st.error(result["error"])
            else:
                st.subheader("Weather Information")
                st.success(result["answer"])

                with st.expander("View raw weather data"):
                    st.json(result["weather_data"])

        except Exception as e:
            st.error(f"An error occurred: {e}")
