from weather_app.models import WeatherAlert

class AlertEngine:
    @staticmethod
    def create_alerts(city_name, weather_payload):
        alerts = []
        daily = weather_payload.get('daily', {})
        highs = daily.get('temperature_2m_max', [])
        rain_sum = daily.get('precipitation_sum', [])
        if highs and any(value is not None and value >= 38 for value in highs):
            alerts.append(('Heatwave', 'High heat alert detected for the coming days.', 'warning'))
        if rain_sum and any(value is not None and value >= 20 for value in rain_sum):
            alerts.append(('Heavy Rain Risk', 'Rain probability is elevated in the forecast.', 'danger'))
        if not alerts:
            alerts.append(('Stable Conditions', 'No severe weather warnings at this time.', 'info'))
        created = []
        for alert_type, message, severity in alerts:
            alert = WeatherAlert.objects.create(
                city_name=city_name,
                alert_type=alert_type,
                message=message,
                severity=severity,
                active=True,
            )
            created.append(alert)
        return created
