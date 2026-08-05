import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

def fetch_london_weather():
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 51.5074,
        "longitude": -0.1278,
        "current_weather": "true"
    }
    
    try:
        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        weather_data = response.json().get("current_weather", {})
        
        temp = weather_data.get("temperature")
        windspeed = weather_data.get("windspeed")
        
        print("--- London Current Weather ---")
        print(f"Temperature: {temp}°C")
        print(f"Wind Speed:  {windspeed} km/h")
        
    except requests.exceptions.RequestException as err:
        print(f"Failed to fetch weather data: {err}")

if __name__ == "__main__":
    fetch_london_weather()