from .utils import save_json, save_text
from .analytics_engine import AnalyticsEngine
from .alert_engine import AlertEngine
from weather_app.models import ForecastReport

class ReportGenerator:
    @staticmethod
    def generate_report(city_name, weather_payload):
        analytics = AnalyticsEngine.build_summary(weather_payload)
        alerts = AlertEngine.create_alerts(city_name, weather_payload)
        report_text = (
            f"City: {city_name}\n"
            f"Forecast Confidence: {analytics['confidence']:.2f}\n"
            f"Temperature Trend: {analytics['temperature_trend']}\n"
            f"Rain Probability: {analytics['rain_probability']}\n"
            f"Humidity Trend: {analytics['humidity_trend']}\n"
            f"Alerts: {[alert.alert_type for alert in alerts]}\n"
        )
        report_path = save_text(f'{city_name.lower().replace(" ", "_")}_weather_report.txt', report_text)
        payload_path = save_json(f'{city_name.lower().replace(" ", "_")}_weather_payload.json', weather_payload)
        report = ForecastReport.objects.create(
            city_name=city_name,
            report_type='weather',
            report_path=report_path,
            summary=report_text,
            payload=weather_payload,
        )
        return report
