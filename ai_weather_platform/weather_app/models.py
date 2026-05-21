from django.db import models
from django.utils import timezone

class CitySearchHistory(models.Model):
    city_name = models.CharField(max_length=128)
    searched_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-searched_at']

    def __str__(self):
        return f"{self.city_name} @ {self.searched_at:%Y-%m-%d %H:%M}"

class WeatherData(models.Model):
    city_name = models.CharField(max_length=128)
    temperature = models.FloatField(null=True, blank=True)
    humidity = models.FloatField(null=True, blank=True)
    wind_speed = models.FloatField(null=True, blank=True)
    pressure = models.FloatField(null=True, blank=True)
    sunrise = models.DateTimeField(null=True, blank=True)
    sunset = models.DateTimeField(null=True, blank=True)
    summary = models.CharField(max_length=256, blank=True)
    raw_json = models.JSONField(blank=True, null=True)
    recorded_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-recorded_at']

    def __str__(self):
        return f"WeatherData({self.city_name}, {self.temperature}°C)"

class WeatherAlert(models.Model):
    city_name = models.CharField(max_length=128)
    alert_type = models.CharField(max_length=64)
    message = models.TextField()
    severity = models.CharField(max_length=24, default='info')
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(default=timezone.now)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.alert_type} - {self.city_name}"

class ForecastReport(models.Model):
    city_name = models.CharField(max_length=128)
    report_type = models.CharField(max_length=64, default='forecast')
    generated_at = models.DateTimeField(default=timezone.now)
    report_path = models.CharField(max_length=256, blank=True)
    summary = models.TextField(blank=True)
    payload = models.JSONField(blank=True, null=True)

    class Meta:
        ordering = ['-generated_at']

    def __str__(self):
        return f"{self.city_name} {self.report_type} @ {self.generated_at:%Y-%m-%d}"
