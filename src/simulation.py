import random

def generate_simulated_weather():

    return {
        "city": "Simulated City",
        "temperature": random.randint(20, 45),
        "humidity": random.randint(40, 95),
        "wind_speed": random.randint(5, 50),

        "hourly_temp": [
            random.randint(20, 45)
            for _ in range(24)
        ],

        "rain_probability": [
            random.randint(0, 100)
            for _ in range(24)
        ]
    }
