
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0.7
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful AI assistant. Answer clearly and naturally."
    ),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])

chat_chain = prompt | llm

def get_response(question, history):
    response = chat_chain.invoke({
        "history": history,
        "question": question
    })
    return response.content
