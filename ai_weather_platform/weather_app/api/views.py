from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from weather_app.models import WeatherData, WeatherAlert, ForecastReport
from weather_app.api.serializers import WeatherDataSerializer, WeatherAlertSerializer, ForecastReportSerializer
from weather_app.services.weather_fetcher import WeatherFetcher

class WeatherAPIView(APIView):
    def get(self, request):
        city = request.query_params.get('city', 'Pune')
        result = WeatherFetcher.fetch_weather(city)
        serializer = WeatherDataSerializer(result['database_instance'])
        return Response({'weather': serializer.data, 'source': 'open-meteo'})

class ForecastAPIView(APIView):
    def get(self, request):
        reports = ForecastReport.objects.order_by('-generated_at')[:8]
        serializer = ForecastReportSerializer(reports, many=True)
        return Response({'reports': serializer.data})

class AlertsAPIView(APIView):
    def get(self, request):
        alerts = WeatherAlert.objects.filter(active=True).order_by('-created_at')[:10]
        serializer = WeatherAlertSerializer(alerts, many=True)
        return Response({'alerts': serializer.data})

class ReportsAPIView(APIView):
    def get(self, request):
        reports = ForecastReport.objects.order_by('-generated_at')[:10]
        serializer = ForecastReportSerializer(reports, many=True)
        return Response({'reports': serializer.data})
