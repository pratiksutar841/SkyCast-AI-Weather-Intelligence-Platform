import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from datetime import datetime
import os

os.makedirs("outputs/charts", exist_ok=True)

def generate_charts(data, alerts):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    hours = list(range(24))

    temperatures = data["hourly_temp"]

    rain_probability = data["rain_probability"]

    humidity_values = np.random.randint(50, 95, size=24)

    # =====================================================
    # TEMPERATURE CHART
    # =====================================================

    plt.figure(figsize=(12, 6))

    plt.plot(
        hours,
        temperatures,
        marker='o',
        linewidth=2
    )

    plt.title("24-Hour Temperature Forecast")

    plt.xlabel("Hours")

    plt.ylabel("Temperature (°C)")

    plt.grid(True)

    temp_chart = f"outputs/charts/temperature_chart_{timestamp}.png"

    plt.savefig(temp_chart)

    plt.close()

    print(f"Saved: {temp_chart}")

    # =====================================================
    # RAIN PROBABILITY CHART
    # =====================================================

    plt.figure(figsize=(12, 6))

    plt.bar(
        hours,
        rain_probability
    )

    plt.title("Rain Probability Forecast")

    plt.xlabel("Hours")

    plt.ylabel("Rain Probability (%)")

    plt.grid(True)

    rain_chart = f"outputs/charts/rain_probability_chart_{timestamp}.png"

    plt.savefig(rain_chart)

    plt.close()

    print(f"Saved: {rain_chart}")

    # =====================================================
    # HUMIDITY CHART
    # =====================================================

    plt.figure(figsize=(12, 6))

    plt.plot(
        hours,
        humidity_values,
        marker='o',
        linewidth=2
    )

    plt.title("Humidity Forecast")

    plt.xlabel("Hours")

    plt.ylabel("Humidity (%)")

    plt.grid(True)

    humidity_chart = f"outputs/charts/humidity_chart_{timestamp}.png"

    plt.savefig(humidity_chart)

    plt.close()

    print(f"Saved: {humidity_chart}")

    # =====================================================
    # COMBINED WEATHER DASHBOARD
    # =====================================================

    fig, axs = plt.subplots(3, 1, figsize=(14, 14))

    # Temperature
    axs[0].plot(hours, temperatures, marker='o')
    axs[0].set_title("Temperature Forecast")
    axs[0].set_xlabel("Hours")
    axs[0].set_ylabel("°C")
    axs[0].grid(True)

    # Rain
    axs[1].bar(hours, rain_probability)
    axs[1].set_title("Rain Probability")
    axs[1].set_xlabel("Hours")
    axs[1].set_ylabel("%")
    axs[1].grid(True)

    # Humidity
    axs[2].plot(hours, humidity_values, marker='o')
    axs[2].set_title("Humidity Forecast")
    axs[2].set_xlabel("Hours")
    axs[2].set_ylabel("%")
    axs[2].grid(True)

    combined_chart = f"outputs/charts/weather_dashboard_{timestamp}.png"

    plt.tight_layout()

    plt.savefig(combined_chart)

    plt.close()

    print(f"Saved: {combined_chart}")

    # =====================================================
    # ALERT SUMMARY IMAGE
    # =====================================================

    plt.figure(figsize=(10, 5))

    alert_count = len(alerts)

    labels = ["Alerts", "Safe"]

    values = [alert_count, max(1, 5 - alert_count)]

    plt.pie(
        values,
        labels=labels,
        autopct='%1.1f%%'
    )

    plt.title("Weather Alert Summary")

    alert_chart = f"outputs/charts/alert_summary_{timestamp}.png"

    plt.savefig(alert_chart)

    plt.close()

    print(f"Saved: {alert_chart}")

    # =====================================================
    # FORECAST HEATMAP
    # =====================================================

    heatmap_data = np.random.randint(
        20,
        45,
        size=(7, 24)
    )

    plt.figure(figsize=(14, 6))

    plt.imshow(
        heatmap_data,
        aspect='auto'
    )

    plt.colorbar(label='Temperature °C')

    plt.title("7-Day Forecast Heatmap")

    plt.xlabel("Hours")

    plt.ylabel("Days")

    heatmap_chart = f"outputs/charts/forecast_heatmap_{timestamp}.png"

    plt.savefig(heatmap_chart)

    plt.close()

    print(f"Saved: {heatmap_chart}")

    # =====================================================
    # SAVE SUMMARY CSV
    # =====================================================

    summary_df = pd.DataFrame({
        "Hour": hours,
        "Temperature": temperatures,
        "Rain Probability": rain_probability,
        "Humidity": humidity_values
    })

    csv_path = f"outputs/charts/weather_summary_{timestamp}.csv"

    summary_df.to_csv(csv_path, index=False)

    print(f"Saved: {csv_path}")