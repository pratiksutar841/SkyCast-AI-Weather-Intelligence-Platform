from django.contrib import admin
from .models import CitySearchHistory, WeatherData, WeatherAlert, ForecastReport

@admin.register(CitySearchHistory)
class CitySearchHistoryAdmin(admin.ModelAdmin):
    list_display = ('city_name', 'searched_at')
    search_fields = ('city_name',)

@admin.register(WeatherData)
class WeatherDataAdmin(admin.ModelAdmin):
    list_display = ('city_name', 'temperature', 'humidity', 'wind_speed', 'pressure', 'recorded_at')
    list_filter = ('city_name',)
    readonly_fields = ('raw_json',)

@admin.register(WeatherAlert)
class WeatherAlertAdmin(admin.ModelAdmin):
    list_display = ('city_name', 'alert_type', 'severity', 'active', 'created_at')
    list_filter = ('severity', 'active')

@admin.register(ForecastReport)
class ForecastReportAdmin(admin.ModelAdmin):
    list_display = ('city_name', 'report_type', 'generated_at')
    search_fields = ('city_name', 'report_type')
