# 🌍 AI Translator – LangChain & Ollama

## 1. Project Overview

AI Translator is a language translation application developed using **LangChain** and **Ollama**.

The application allows users to translate text between different languages using a locally running Large Language Model (LLM).

The objective is to demonstrate how LangChain can connect an LLM to a structured prompt and create a reusable translation chain.

## 2. Objectives

- Build a simple AI-powered translation application.
- Integrate a local LLM using Ollama.
- Understand LangChain prompt templates and chains.
- Provide an interactive interface using Streamlit.
- Test translation between multiple languages.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| LangChain | LLM application framework |
| ChatOllama | Connects LangChain to Ollama |
| Llama 3.2 (3B) | Local language model |
| Streamlit | User interface |

## 4. Project Structure

```text
project_1_translator/
│
├── app.py
├── translator.py
└── README.md
```

### File Description

- `app.py`: Implements the Streamlit user interface.
- `translator.py`: Defines the translation logic using LangChain.

## 5. Architecture

The application follows this workflow:

1. The user selects the source and target languages.
2. The user enters the text to translate.
3. Streamlit sends the information to the translation function.
4. LangChain builds the prompt using `ChatPromptTemplate`.
5. The prompt is passed to the local Llama 3.2 model through Ollama.
6. The model generates the translation.
7. Streamlit displays the translated text.

```text
User Input
    |
    v
Streamlit Interface
    |
    v
translate_text()
    |
    v
ChatPromptTemplate
    |
    v
LangChain Chain
    |
    v
ChatOllama
    |
    v
Llama 3.2 (3B)
    |
    v
Translated Text
```

## 6. LangChain Implementation

### ChatOllama

`ChatOllama` connects the application to the locally installed Llama 3.2 model.

### ChatPromptTemplate

`ChatPromptTemplate` defines the instructions given to the model, including:

- Source language
- Target language
- Text to translate

### LCEL – LangChain Expression Language

The following expression creates the translation chain:

```python
translation_chain = prompt | llm
```

The pipe operator connects the prompt to the language model.

### Invoke Method

The `invoke()` method executes the chain with the user's input and returns the model response.

## 7. Installation and Execution

### Prerequisites

- Python 3.12
- Ollama
- Llama 3.2 (3B)

### Install Dependencies

From the main project directory:

```bash
pip install langchain langchain-core langchain-ollama streamlit
```

### Download the Model

```bash
ollama pull llama3.2:3b
```

### Run the Application

From the main project directory:

```bash
streamlit run project_1_translator/app.py
```

## 8. Test Cases

| Test | Input | Expected Result |
|---|---|---|
| English to French | Hello, how are you? | Bonjour, comment allez-vous ? |
| French to English | Bonjour tout le monde. | Hello everyone. |
| English to Arabic | Artificial Intelligence | الذكاء الاصطناعي |
| Empty input | Empty text | Warning message |
| Same source and target | English → English | Warning message |

## 9. Limitations

- Translation quality depends on the selected language model.
- Some expressions and cultural references may not be translated accurately.
- The local model requires sufficient computer resources.
- The application currently supports a predefined list of languages.

## 10. Possible Improvements

- Automatically detect the source language.
- Support additional languages.
- Add translation history.
- Allow document translation.
- Compare translation quality across different LLMs.
- Add an option to preserve the original formatting.

## 11. Conclusion

This project demonstrates how LangChain simplifies the development of LLM-powered applications.

By combining `ChatPromptTemplate`, `ChatOllama`, and LCEL, we created a reusable translation chain connected to a local language model.

The project provides a practical introduction to prompt engineering and LLM integration using LangChain.