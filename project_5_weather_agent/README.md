# Project 5 – AI Weather Assistant with LangGraph

## Overview

This project is an AI-powered weather assistant that answers natural language questions about weather conditions in different cities.

It combines LangGraph, LangChain, Ollama, and the Open-Meteo API to retrieve weather information and generate clear, conversational responses.

Users can ask questions such as:

- What is the weather in Tunis?
- Tell me the weather in Paris.
- What is the weather in London?

## Objectives

- Build an AI weather assistant.
- Retrieve real-time weather information using an external API.
- Understand how LangGraph manages an AI workflow.
- Use LLMs to extract information and generate natural language responses.
- Implement a Streamlit interface for user interaction.

## Technologies Used

- **Python** – Main programming language.
- **Streamlit** – Web application interface.
- **LangGraph** – Workflow orchestration.
- **LangChain** – LLM integration and prompt management.
- **Ollama** – Local LLM execution.
- **Llama 3.2 (3B)** – Language model.
- **Open-Meteo API** – Weather and geocoding data.
- **Requests** – HTTP requests.

## Project Structure

```text
project_5_weather_agent/
├── app.py
├── graph.py
├── tools.py
└── README.md
```

## Architecture

The application follows a graph-based workflow with three main nodes.

### 1. Extract City

The LLM analyzes the user's question and identifies the requested city.

### 2. Fetch Weather

The application calls the Open-Meteo API to retrieve weather information, including:

- Temperature
- Apparent temperature
- Relative humidity
- Wind speed
- Precipitation
- Weather condition code

### 3. Generate Answer

The retrieved weather data is sent to the LLM, which generates a clear and natural language response.

### Workflow

```text
User Question
     |
     v
Extract City
     |
     v
Fetch Weather
     |
     v
Check for Errors
     |
     +------ Error ------> END
     |
     v
Generate Answer
     |
     v
    END
```

## LangGraph Components

| Component | Description |
|---|---|
| `TypedDict` | Defines the graph state structure. |
| `StateGraph` | Creates the graph workflow. |
| `add_node()` | Adds processing nodes. |
| `add_edge()` | Connects nodes. |
| `add_conditional_edges()` | Defines conditional transitions. |
| `set_entry_point()` | Defines the starting node. |
| `compile()` | Compiles the graph into an executable workflow. |
| `invoke()` | Executes the graph with an initial state. |

## LangChain Components

- **ChatOllama:** Connects the application to the local Llama 3.2 model.
- **ChatPromptTemplate:** Defines the instructions sent to the LLM.
- **LCEL Chain:** Combines prompts and the language model using the `|` operator.
- **invoke():** Executes the LLM chain.

## Installation

Install the required dependencies:

```bash
pip install streamlit requests langchain langchain-core langchain-ollama langgraph
```

Install Ollama and download the model:

```bash
ollama pull llama3.2:3b
```

Make sure Ollama is running before launching the application.

## Running the Application

From the project root directory:

```bash
streamlit run project_5_weather_agent/app.py
```

## Test Cases

| Test | Input | Expected Result |
|---|---|---|
| Test 1 | What is the weather in Tunis? | Weather information for Tunis |
| Test 2 | Tell me the weather in Paris. | Weather information for Paris |
| Test 3 | What is the weather in London? | Weather information for London |
| Test 4 | What is the weather? | Request for a city name |
| Test 5 | What is the weather in an unknown city? | Error message |

## Limitations

- Weather information depends on the availability of the Open-Meteo API.
- The LLM may occasionally extract the wrong city name.
- The application currently focuses on current weather conditions.
- The assistant does not yet support multi-city comparisons.
- The application requires an active internet connection for weather retrieval.

## Possible Improvements

- Add weather forecasts for the next seven days.
- Support multiple cities in one question.
- Add weather icons and visualizations.
- Improve error handling.
- Add conversational memory.
- Support additional languages.
- Allow users to ask follow-up questions.

## Conclusion

This project demonstrates how LangGraph can orchestrate a multi-step AI workflow.

Unlike a simple LangChain chain, LangGraph provides explicit state management, nodes, edges, and conditional transitions.

The combination of LangGraph, LangChain, Ollama, and Open-Meteo creates a practical AI assistant capable of retrieving external information and answering natural language questions.