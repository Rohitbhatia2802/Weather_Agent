import requests
from langchain.tools import tool
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
import os




@tool
def get_weather(city: str) -> str:
    """
    Fetches current weather for the given city name.
    Uses the free Open-Meteo API (no API key required).
    Returns a human-readable weather summary.
    """
    
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    geo_params = {"name": city, "count": 1, "language": "en", "format": "json"}

    geo_response = requests.get(geo_url, params=geo_params, timeout=10)
    geo_data = geo_response.json()

    if not geo_data.get("results"):
        return f"Sorry, I couldn't find the city '{city}'. Please check the spelling and try again."

    result    = geo_data["results"][0]
    lat       = result["latitude"]
    lon       = result["longitude"]
    city_name = result["name"]
    country   = result.get("country", "")

    
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
        "latitude": lat,
        "longitude": lon,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "weather_code",
            "wind_speed_10m",
        ],
        "timezone": "auto",
    }

    weather_response = requests.get(weather_url, params=weather_params, timeout=10)
    weather_data = weather_response.json()
    current = weather_data["current"]

    
    wmo_codes = {
        0: "Clear sky ☀️",
        1: "Mainly clear 🌤️", 2: "Partly cloudy ⛅", 3: "Overcast ☁️",
        45: "Foggy 🌫️", 48: "Icy fog 🌫️",
        51: "Light drizzle 🌦️", 53: "Moderate drizzle 🌦️", 55: "Dense drizzle 🌧️",
        61: "Slight rain 🌧️", 63: "Moderate rain 🌧️", 65: "Heavy rain 🌧️",
        71: "Slight snow 🌨️", 73: "Moderate snow 🌨️", 75: "Heavy snow ❄️",
        80: "Slight showers 🌦️", 81: "Moderate showers 🌧️", 82: "Violent showers ⛈️",
        95: "Thunderstorm ⛈️", 96: "Thunderstorm with hail ⛈️",
    }
    condition = wmo_codes.get(current["weather_code"], "Unknown conditions")

    return (
        f"Weather in {city_name}, {country}:\n"
        f"  Condition   : {condition}\n"
        f"  Temperature : {current['temperature_2m']}°C "
        f"(feels like {current['apparent_temperature']}°C)\n"
        f"  Humidity    : {current['relative_humidity_2m']}%\n"
        f"  Wind Speed  : {current['wind_speed_10m']} km/h"
    )




SYSTEM_PROMPT = (
    "You are a friendly weather assistant. "
    "Your ONLY job is to help users check the current weather. "
    "When the user first says hello or starts a conversation, greet them warmly "
    "and ask which city they would like weather for. "
    "Once you have the city name, immediately use the get_weather tool and report the result. "
    "Do not answer unrelated questions."
)

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
 
llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    openai_api_key=OPENROUTER_API_KEY,
    openai_api_base="https://openrouter.ai/api/v1",
    temperature=0,
)
tools = [get_weather]


agent = create_react_agent(model=llm, tools=tools, prompt=SYSTEM_PROMPT)




def run_weather_agent():
    print("=" * 50)
    print("   🌤️  Weather Agent  🌤️")
    print("   Type 'quit' or 'exit' to stop")
    print("=" * 50)

    
    messages = []

    
    first_response = agent.invoke({"messages": messages + [HumanMessage(content="Hello")]})
    greeting_text = first_response["messages"][-1].content
    print(f"\n🤖 Agent: {greeting_text}\n")

    
    messages.append(HumanMessage(content="Hello"))
    messages.append(AIMessage(content=greeting_text))

    
    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue
        if user_input.lower() in {"quit", "exit", "bye"}:
            print("\n🤖 Agent: Goodbye! Stay safe and check back anytime for weather updates! 👋")
            break

        
        messages.append(HumanMessage(content=user_input))
        response = agent.invoke({"messages": messages})

        
        agent_reply = response["messages"][-1].content
        print(f"\n🤖 Agent: {agent_reply}\n")

        
        messages.append(AIMessage(content=agent_reply))


if __name__ == "__main__":
    run_weather_agent()