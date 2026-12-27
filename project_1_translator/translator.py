
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a professional translator. Translate the given text from {source_language} to {target_language}. Return only the translation."),
    ("human", "{text}")
])

translation_chain = prompt | llm

def translate_text(text, source_language, target_language):
    response = translation_chain.invoke({
        "text": text,
        "source_language": source_language,
        "target_language": target_language
    })
    return response.content
