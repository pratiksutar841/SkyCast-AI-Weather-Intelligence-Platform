import os
import requests
from datetime import datetime
from time import sleep
from django.utils.timezone import make_aware
from .utils import save_json
from weather_app.models import WeatherData, CitySearchHistory

BASE_URL = os.getenv('OPENMETEO_BASE_URL', 'https://api.open-meteo.com/v1/forecast')
CITY_COORDINATES = {
    'Pune': {'latitude': 18.5204, 'longitude': 73.8567},
    'Mumbai': {'latitude': 19.0760, 'longitude': 72.8777},
    'Delhi': {'latitude': 28.7041, 'longitude': 77.1025},
    'Bengaluru': {'latitude': 12.9716, 'longitude': 77.5946},
    'Chennai': {'latitude': 13.0827, 'longitude': 80.2707},
    'Hyderabad': {'latitude': 17.3850, 'longitude': 78.4867},
    'Kochi': {'latitude': 9.9312, 'longitude': 76.2673},
    'Chandigarh': {'latitude': 30.7333, 'longitude': 76.7794},
}

class WeatherFetcher:
    @staticmethod
    def geocode_city(city_name):
        city_key = city_name.strip().title()
        if city_key in CITY_COORDINATES:
            return CITY_COORDINATES[city_key]
        return CITY_COORDINATES['Pune']

    @staticmethod
    def fetch_weather(city_name):
        location = WeatherFetcher.geocode_city(city_name)
        params = {
            'latitude': location['latitude'],
            'longitude': location['longitude'],
            'hourly': 'temperature_2m,relativehumidity_2m,precipitation_probability,pressure_msl,windspeed_10m',
            'daily': 'temperature_2m_max,temperature_2m_min,precipitation_sum,sunrise,sunset',
            'current_weather': 'true',
            'timezone': 'auto',
        }
        attempts = 0
        response = None
        while attempts < 3:
            try:
                response = requests.get(BASE_URL, params=params, timeout=10)
                response.raise_for_status()
                break
            except requests.RequestException:
                attempts += 1
                sleep(1)
        data = response.json() if response is not None else {}
        city_record = CitySearchHistory.objects.create(city_name=city_name)
        weather_data = WeatherData.objects.create(
            city_name=city_name,
            temperature=data.get('current_weather', {}).get('temperature'),
            humidity=None,
            wind_speed=data.get('current_weather', {}).get('windspeed'),
            pressure=None,
            summary='Live forecast available',
            raw_json=data,
            recorded_at=make_aware(datetime.utcnow()),
        )
        save_json(f'weather_data_{city_name.lower().replace(" ", "_")}.json', data)
        return {'database_instance': weather_data, 'raw': data, 'search_history': city_record}
