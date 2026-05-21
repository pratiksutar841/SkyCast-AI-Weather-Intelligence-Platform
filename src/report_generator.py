import pandas as pd
from datetime import datetime
import json

def save_reports(data, alerts):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    df = pd.DataFrame({
        "Temperature": data["hourly_temp"],
        "Rain Probability": data["rain_probability"]
    })

    csv_path = f"outputs/reports/weather_report_{timestamp}.csv"

    df.to_csv(csv_path, index=False)

    json_data = {
        "weather": data,
        "alerts": alerts
    }

    json_path = f"outputs/json/weather_data_{timestamp}.json"

    with open(json_path, "w") as file:
        json.dump(json_data, file, indent=4)

    print(f"\nCSV Report Saved: {csv_path}")
    print(f"JSON Report Saved: {json_path}")