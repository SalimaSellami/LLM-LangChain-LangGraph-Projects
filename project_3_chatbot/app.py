
import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
from chatbot import get_response

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 AI Chatbot")
st.write("A conversational assistant powered by LangChain and Ollama.")

if "history" not in st.session_state:
    st.session_state.history = []

if st.button("Clear conversation"):
    st.session_state.history = []
    st.rerun()

for message in st.session_state.history:
    if isinstance(message, HumanMessage):
        role = "user"
    else:
        role = "assistant"

    with st.chat_message(role):
        st.write(message.content)

question = st.chat_input("Type your message...")

if question:
    st.chat_message("user").write(question)

    with st.spinner("Thinking..."):
        try:
            response = get_response(
                question,
                st.session_state.history
            )

            st.session_state.history.append(
                HumanMessage(content=question)
            )
            st.session_state.history.append(
                AIMessage(content=response)
            )

            with st.chat_message("assistant"):
                st.write(response)

        except Exception as e:
            st.error(f"Chatbot error: {e}")
