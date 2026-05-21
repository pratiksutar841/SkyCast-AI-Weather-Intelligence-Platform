def generate_alerts(data):

    alerts = []

    if data["temperature"] > 35:
        alerts.append("High Temperature Alert")

    if data["humidity"] > 80:
        alerts.append("High Humidity Alert")

    if data["wind_speed"] > 40:
        alerts.append("Strong Wind Alert")

    if max(data["rain_probability"]) > 70:
        alerts.append("Heavy Rain Expected")

    return alerts