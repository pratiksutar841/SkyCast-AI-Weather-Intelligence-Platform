from rest_framework import serializers
from weather_app.models import WeatherData, WeatherAlert, ForecastReport

class WeatherDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = WeatherData
        fields = '__all__'

class WeatherAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = WeatherAlert
        fields = '__all__'

class ForecastReportSerializer(serializers.ModelSerializer):
    class Meta:
        model = ForecastReport
        fields = '__all__'
