# Project 4 – AI OCR Assistant with LangChain

## Overview

This project is an AI-powered OCR (Optical Character Recognition) application that extracts text from images and analyzes it using a Large Language Model (LLM).

It combines **Tesseract OCR** for text extraction with **LangChain and Ollama** for text analysis and summarization.

## Objectives

- Extract text from images.
- Process the extracted text using an AI model.
- Generate a clear summary of the extracted content.
- Understand how LangChain integrates an LLM into an OCR application.

## Technologies Used

- **Python** – Main programming language.
- **Streamlit** – Web application interface.
- **Tesseract OCR** – Text extraction from images.
- **Pytesseract** – Python interface for Tesseract.
- **Pillow (PIL)** – Image processing.
- **LangChain** – LLM application framework.
- **Ollama** – Local LLM execution.
- **Llama 3.2 (3B)** – Language model.

## Project Structure

```text
project_4_ocr/
├── app.py
├── ocr.py
└── README.md
```

## How It Works

The application follows four main steps:

1. **Image Upload:** The user uploads an image containing text.
2. **Text Extraction:** Tesseract OCR detects and extracts text from the image.
3. **AI Analysis:** The extracted text is sent to a LangChain processing chain.
4. **Summarization:** The LLM generates a summary of the extracted content.

## LangChain Components

- **ChatOllama:** Connects the application to the local Llama 3.2 model.
- **ChatPromptTemplate:** Defines the instructions sent to the language model.
- **LCEL Chain:** Combines the prompt and LLM using the `|` operator.
- **invoke():** Executes the chain and returns the model's response.

**Important:** Tesseract performs OCR. LangChain does not extract text from images; it manages the interaction with the LLM to analyze the extracted text.

## Installation

Install the required dependencies:

```bash
pip install streamlit pytesseract pillow langchain langchain-core langchain-ollama
```

Install Tesseract OCR for Windows and ensure that its executable is available at:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

Make sure Ollama is installed and the model is downloaded:

```bash
ollama pull llama3.2:3b
```

## Running the Application

From the project root directory:

```bash
streamlit run project_4_ocr/app.py
```

## Test Cases

| Test | Input | Expected Result |
|---|---|---|
| Test 1 | Image containing a short sentence | Text extracted correctly |
| Test 2 | Image containing a paragraph | Paragraph extracted and summarized |
| Test 3 | Image without readable text | Warning displayed |
| Test 4 | Image containing structured information | Extracted content analyzed by the LLM |

## Limitations

- OCR accuracy depends on image quality.
- Blurry or low-resolution images may produce incorrect text.
- Complex layouts and handwriting may not be recognized accurately.
- The AI-generated summary may omit some details.
- The application currently supports PNG and JPG images.

## Possible Improvements

- Add support for PDF documents.
- Support multiple languages.
- Improve image preprocessing.
- Add structured information extraction.
- Allow users to download the extracted text and summary.

## Conclusion

This project demonstrates how traditional OCR technology can be combined with Large Language Models.

Tesseract extracts text from images, while LangChain connects the extracted content to an LLM for intelligent analysis and summarization.