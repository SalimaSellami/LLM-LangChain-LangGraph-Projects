
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from tools import get_weather


class WeatherState(TypedDict):
    question: str
    city: str
    weather_data: dict
    answer: str
    error: str


llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


def extract_city(state: WeatherState):
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Extract the city name from the user's weather question. "
            "Return only the city name. If no city is mentioned, return NONE."
        ),
        ("human", "{question}")
    ])

    chain = prompt | llm
    response = chain.invoke({"question": state["question"]})
    city = response.content.strip()

    if city.upper() == "NONE" or not city:
        return {"error": "Please specify a city."}

    return {"city": city, "error": ""}


def fetch_weather(state: WeatherState):
    try:
        weather_data = get_weather(state["city"])
        return {"weather_data": weather_data, "error": ""}
    except Exception as e:
        return {"error": str(e)}


def generate_answer(state: WeatherState):
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are a helpful weather assistant. "
            "Answer the user's question using only the provided weather data. "
            "Explain the conditions clearly and mention the temperature, "
            "humidity, wind speed and precipitation when available."
        ),
        (
            "human",
            "Question: {question}\nWeather data: {weather_data}"
        )
    ])

    chain = prompt | llm
    response = chain.invoke({
        "question": state["question"],
        "weather_data": state["weather_data"]
    })

    return {"answer": response.content}


def route_after_weather(state: WeatherState):
    if state.get("error"):
        return "error"
    return "generate"


def build_graph():
    graph = StateGraph(WeatherState)

    graph.add_node("extract_city", extract_city)
    graph.add_node("fetch_weather", fetch_weather)
    graph.add_node("generate_answer", generate_answer)

    graph.set_entry_point("extract_city")

    graph.add_edge("extract_city", "fetch_weather")

    graph.add_conditional_edges(
        "fetch_weather",
        route_after_weather,
        {
            "generate": "generate_answer",
            "error": END
        }
    )

    graph.add_edge("generate_answer", END)

    return graph.compile()


weather_graph = build_graph()
