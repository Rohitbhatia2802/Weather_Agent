# 🌤️ Weather Agent

A conversational AI Weather Assistant built using **LangChain**, **LangGraph**, and **OpenRouter**. The agent asks the user for a city name, retrieves real-time weather information using the Open-Meteo API, and responds in a natural conversational manner.

---

## 🚀 Features

* Interactive command-line weather assistant
* Real-time weather information
* City-to-coordinate conversion using Geocoding API
* Weather retrieval using Open-Meteo API
* Tool-calling agent powered by LangGraph
* OpenRouter integration with GPT-4o Mini
* Maintains conversation history during the session

---

## 📁 Project Structure

```text
weather_agent/
├── weather_agent.py     # Main application
├── requirements.txt     # Project dependencies
├── README.md            # Project documentation
├── .gitignore           # Git ignore rules
└── .env                 # API key (not committed to GitHub)
```

---

## 🛠️ Technologies Used

* Python
* LangChain
* LangGraph
* OpenRouter
* GPT-4o Mini
* Open-Meteo API
* Requests

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/weather-agent.git
cd weather-agent
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure API Key

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

Example:

```env
OPENROUTER_API_KEY=sk-or-v1-xxxxxxxxxxxxxxxxxxxxxxxx
```

---

## ▶️ Run the Application

```bash
python weather_agent.py
```

---

## 💬 Example Conversation

```text
==================================================
   🌤️ Weather Agent 🌤️
==================================================

🤖 Agent: Hello! Which city would you like the weather for?

You: Mumbai

🤖 Agent:
Weather in Mumbai, India:
Condition   : Partly cloudy ⛅
Temperature : 32°C (feels like 38°C)
Humidity    : 78%
Wind Speed  : 14 km/h

You: Delhi

🤖 Agent:
Weather in Delhi, India:
Condition   : Clear sky ☀️
Temperature : 41°C (feels like 44°C)
Humidity    : 25%
Wind Speed  : 9 km/h
```

---

## 🧠 System Architecture

```text
User
 │
 ▼
LangGraph Agent
 │
 ▼
get_weather Tool
 │
 ├── Geocoding API
 │      └── Converts city name to coordinates
 │
 └── Open-Meteo Weather API
        └── Returns current weather data
 │
 ▼
LLM Formats Response
 │
 ▼
User Receives Weather Information
```

---

## 🌐 APIs Used

### 1. Open-Meteo Geocoding API

Converts a city name into latitude and longitude coordinates.

Example:

```text
Mumbai
   ↓
Latitude: 19.07
Longitude: 72.87
```

### 2. Open-Meteo Weather API

Retrieves current weather information using the coordinates obtained from the Geocoding API.

Data returned includes:

* Temperature
* Apparent Temperature
* Humidity
* Weather Condition
* Wind Speed

### 3. OpenRouter

Provides access to Large Language Models used by the agent to understand user requests and decide when to call tools.

Model used:

```text
openai/gpt-4o-mini
```

---

## 🔄 Application Flow

```text
User enters city
      ↓
Agent receives request
      ↓
Agent calls get_weather tool
      ↓
Geocoding API returns coordinates
      ↓
Weather API returns weather data
      ↓
Agent formats response
      ↓
Weather displayed to user
```

---

## 📦 Dependencies

Generate requirements file using:

```bash
pip freeze > requirements.txt
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🐛 Troubleshooting

| Issue               | Solution                                        |
| ------------------- | ----------------------------------------------- |
| Invalid API Key     | Verify OPENROUTER_API_KEY in .env               |
| ModuleNotFoundError | Run pip install -r requirements.txt             |
| City Not Found      | Verify city spelling                            |
| Slow Response       | Normal, two API calls are made for each request |

---

## 📄 License

This project was developed as part of a LangChain AI Agent assignment for educational purposes.
