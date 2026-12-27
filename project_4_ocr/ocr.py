
import pytesseract
from PIL import Image
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are an assistant that analyzes extracted text.
Summarize the text clearly and identify its main ideas."""
    ),
    ("human", "{text}")
])

analysis_chain = prompt | llm

def extract_text(image):
    extracted_text = pytesseract.image_to_string(
        Image.open(image)
    )
    return extracted_text.strip()

def analyze_text(text):
    response = analysis_chain.invoke({
        "text": text
    })
    return response.content
