import numpy as np
import pandas as pd

class AnalyticsEngine:
    @staticmethod
    def build_summary(weather_payload):
        daily = weather_payload.get('daily', {})
        if not daily:
            return {
                'temperature_trend': [],
                'humidity_trend': [],
                'rain_probability': [],
                'confidence': 0.0,
            }
        temps = daily.get('temperature_2m_max', [])
        rain = daily.get('precipitation_sum', [])
        summary = {
            'temperature_trend': temps,
            'rain_probability': rain,
            'humidity_trend': [],
            'confidence': float(np.clip(np.mean(temps) / 40.0, 0, 1)),
        }
        if len(temps) > 0:
            humidity_guess = np.clip(np.array(temps) * 2.3, 0, 100).tolist()
            summary['humidity_trend'] = humidity_guess
        return summary

    @staticmethod
    def detect_heatwave(weather_payload):
        daily = weather_payload.get('daily', {})
        highs = daily.get('temperature_2m_max', [])
        return any(value is not None and value >= 38 for value in highs)
