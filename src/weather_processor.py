def process_weather_data(data):

    current = data["current"]

    processed = {
        "city": data["city_name"],
        "temperature": current["temperature_2m"],
        "humidity": current["relative_humidity_2m"],
        "wind_speed": current["wind_speed_10m"],
        "hourly_temp": data["hourly"]["temperature_2m"][:24],
        "rain_probability": data["hourly"]["precipitation_probability"][:24]
    }

    return processed