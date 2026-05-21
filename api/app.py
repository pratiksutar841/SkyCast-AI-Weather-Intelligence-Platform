from fastapi import FastAPI
from src.weather_fetcher import get_weather_data
from src.weather_processor import process_weather_data
from src.alert_engine import generate_alerts

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Weather Forecast API Running"}

@app.get("/weather/{city}")
def weather(city: str):

    weather_data = get_weather_data(city)

    processed = process_weather_data(weather_data)

    alerts = generate_alerts(processed)

    return {
        "weather": processed,
        "alerts": alerts
    }