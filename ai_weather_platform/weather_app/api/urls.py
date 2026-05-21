from django.urls import path
from .views import WeatherAPIView, ForecastAPIView, AlertsAPIView, ReportsAPIView

urlpatterns = [
    path('weather/', WeatherAPIView.as_view(), name='weather_api'),
    path('forecast/', ForecastAPIView.as_view(), name='forecast_api'),
    path('alerts/', AlertsAPIView.as_view(), name='alerts_api'),
    path('reports/', ReportsAPIView.as_view(), name='reports_api'),
]
