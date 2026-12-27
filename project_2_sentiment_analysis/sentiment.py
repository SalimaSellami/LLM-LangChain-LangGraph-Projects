
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are a sentiment analysis assistant.
Analyze the sentiment of the provided text.

Classify it into exactly one category:
POSITIVE, NEGATIVE, or NEUTRAL.

Return your answer using this format:
Sentiment: [CATEGORY]
Explanation: [Short explanation]"""
    ),
    ("human", "{text}")
])

sentiment_chain = prompt | llm

def analyze_sentiment(text):
    response = sentiment_chain.invoke({
        "text": text
    })
    return response.content
