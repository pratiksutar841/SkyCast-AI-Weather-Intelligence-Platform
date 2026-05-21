import requests
from requests.exceptions import RequestException

# =====================================================
# CITY ALIAS MAPPING
# =====================================================

CITY_ALIASES = {

    "delhincr": "New Delhi",
    "delhi ncr": "New Delhi",
    "ncr": "New Delhi",

    "bangalore": "Bengaluru",

    "gurgaon": "Gurugram",

    "bombay": "Mumbai",

    "madras": "Chennai",

    "calcutta": "Kolkata"
}

# =====================================================
# NORMALIZE CITY NAME
# =====================================================

def normalize_city(city):

    city_lower = city.lower().strip()

    return CITY_ALIASES.get(city_lower, city)

# =====================================================
# GET CITY COORDINATES
# =====================================================

def get_coordinates(city):

    try:

        city = normalize_city(city)

        geo_url = (
            f"https://geocoding-api.open-meteo.com/v1/search"
            f"?name={city}"
        )

        response = requests.get(
            geo_url,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        if "results" not in data:

            raise Exception(
                f"City '{city}' not found"
            )

        result = data["results"][0]

        latitude = result["latitude"]
        longitude = result["longitude"]
        city_name = result["name"]

        return latitude, longitude, city_name

    except RequestException:

        raise Exception(
            "Failed to fetch city coordinates. "
            "Check internet connection."
        )

# =====================================================
# FETCH WEATHER DATA
# =====================================================

def get_weather_data(city):

    try:

        latitude, longitude, city_name = get_coordinates(city)

        weather_url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={latitude}"
            f"&longitude={longitude}"
            f"&current=temperature_2m,"
            f"relative_humidity_2m,"
            f"wind_speed_10m"
            f"&hourly=temperature_2m,"
            f"precipitation_probability"
            f"&forecast_days=2"
        )

        response = requests.get(
            weather_url,
            timeout=20
        )

        response.raise_for_status()

        data = response.json()

        data["city_name"] = city_name

        return data

    except requests.exceptions.Timeout:

        raise Exception(
            "Weather API timed out."
        )

    except requests.exceptions.ConnectionError:

        raise Exception(
            "Internet connection error."
        )

    except requests.exceptions.HTTPError:

        raise Exception(
            "Weather API HTTP error."
        )

    except Exception as e:

        raise Exception(
            f"Weather Fetch Error: {e}"
        )