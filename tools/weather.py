import os
import requests
from dotenv import load_dotenv

load_dotenv()


def get_weather(city: str):

    # Get API key
    api_key = os.getenv("OPEN_WEATHER_API_KEY")

    if not api_key:
        raise ValueError("OPEN_WEATHER_API_KEY not found")

    # OpenWeather API endpoint
    url = "https://api.openweathermap.org/data/2.5/weather"

    # Request parameters
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    # Send request
    response = requests.get(url, params=params, timeout=10)

    # Check response
    if response.status_code != 200:
        return {
            "error": response.json().get("message", "Weather request failed")
        }

    # Convert JSON response
    data = response.json()

    # Return weather information
    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "description": data["weather"][0]["description"],
        "humidity": data["main"]["humidity"]
    }


