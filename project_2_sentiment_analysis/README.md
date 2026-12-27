# 📊 AI Sentiment Analysis – LangChain & Ollama

## 1. Project Overview

AI Sentiment Analysis is a text classification application developed using **LangChain** and **Ollama**.

The application analyzes textual input and identifies its sentiment as one of three categories:

- **Positive**: Expresses satisfaction, happiness, or appreciation.
- **Negative**: Expresses dissatisfaction, criticism, or disappointment.
- **Neutral**: Contains no clearly positive or negative sentiment.

The application also provides a short explanation of the predicted sentiment.

## 2. Objectives

- Develop an AI-powered sentiment analysis application.
- Understand how LLMs can perform text classification.
- Integrate a local language model using Ollama.
- Use LangChain to structure prompts and execute model calls.
- Build an interactive interface using Streamlit.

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
project_2_sentiment_analysis/
│
├── app.py
├── sentiment.py
└── README.md
```

### File Description

- `app.py`: Implements the Streamlit interface.
- `sentiment.py`: Contains the sentiment analysis logic using LangChain.

## 5. Application Architecture

The application follows this workflow:

1. The user enters a text.
2. Streamlit collects the input.
3. The `analyze_sentiment()` function receives the text.
4. LangChain constructs the prompt using `ChatPromptTemplate`.
5. The prompt is sent to Llama 3.2 through `ChatOllama`.
6. The model classifies the sentiment.
7. The application displays the sentiment and its explanation.

```text
User Input
    |
    v
Streamlit Interface
    |
    v
analyze_sentiment()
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
Sentiment + Explanation
```

## 6. LangChain Implementation

### ChatOllama

`ChatOllama` connects the application to the locally installed Llama 3.2 model.

### ChatPromptTemplate

`ChatPromptTemplate` defines the instructions for the sentiment analysis task.

The prompt specifies three possible categories:

- POSITIVE
- NEGATIVE
- NEUTRAL

It also requests a short explanation of the classification.

### LCEL – LangChain Expression Language

The following expression creates the sentiment analysis chain:

```python
sentiment_chain = prompt | llm
```

The pipe operator connects the prompt to the language model.

### Invoke Method

The `invoke()` method executes the chain with the provided text and returns the model's response.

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
streamlit run project_2_sentiment_analysis/app.py
```

## 8. Test Cases

| Test | Input | Expected Sentiment |
|---|---|---|
| Positive | I love this product. It is amazing! | POSITIVE |
| Negative | This service is terrible. I am disappointed. | NEGATIVE |
| Neutral | The meeting is scheduled for Monday at 10 AM. | NEUTRAL |
| Empty input | Empty text | Warning message |

The expected classifications should be compared with the actual model responses.

## 9. Limitations

- Classification accuracy depends on the selected language model.
- Sarcasm and irony can be difficult to interpret.
- Mixed emotions may lead to ambiguous classifications.
- The model may occasionally produce an incorrect classification.
- The application does not currently provide a numerical confidence score.

## 10. Possible Improvements

- Add emotion detection (joy, anger, sadness, etc.).
- Support multiple languages.
- Add confidence scores through a structured output format.
- Analyze multiple reviews at once.
- Visualize sentiment statistics using charts.
- Evaluate classification performance using a labeled dataset.

## 11. Conclusion

This project demonstrates how LangChain can be used to build an LLM-powered text classification application.

By combining `ChatPromptTemplate`, `ChatOllama`, and LCEL, we developed a reusable sentiment analysis chain capable of identifying positive, negative, and neutral opinions.

The project provides practical experience with prompt engineering, text classification, and local LLM integration.