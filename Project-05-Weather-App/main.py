import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather(city):
    if not API_KEY:
        print("API key missing. Add it to your local .env file."); return
    try:
        response = requests.get("https://api.openweathermap.org/data/2.5/weather",
            params={"q": city, "appid": API_KEY, "units": "metric"}, timeout=15)
        if response.status_code == 404:
            print("City not found."); return
        if response.status_code == 401:
            print("API key invalid or not activated."); return
        response.raise_for_status()
        data = response.json()
        print(f"Weather in {data['name']}, {data['sys']['country']}")
        print("Temperature:", data["main"]["temp"], "C")
        print("Feels like:", data["main"]["feels_like"], "C")
        print("Humidity:", data["main"]["humidity"], "%")
        print("Condition:", data["weather"][0]["description"])
        print("Wind:", data["wind"]["speed"], "m/s")
    except requests.RequestException as error: print("Weather request failed:", error)

city = input("Enter city name: ").strip()
if city: get_weather(city)
else: print("Please enter a city.")
