from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CitySearchForm
from .services.weather_fetcher import WeatherFetcher
from .services.analytics_engine import AnalyticsEngine
from .services.visualizer import Visualizer
from .services.report_generator import ReportGenerator

PRESET_CITIES = ['Pune', 'Mumbai', 'Delhi', 'Bengaluru', 'Chennai', 'Hyderabad', 'Kochi', 'Chandigarh']

def index(request):
    weather = None
    graph_files = []
    if request.method == 'POST':
        form = CitySearchForm(request.POST)
        if form.is_valid():
            city_name = form.cleaned_data['city_name']
            result = WeatherFetcher.fetch_weather(city_name)
            weather = result['raw']
            analytics = AnalyticsEngine.build_summary(weather)
            graph_files.append(Visualizer.save_line_chart(analytics['temperature_trend'], list(range(len(analytics['temperature_trend']))), '7-Day Temperature Trend', f'{city_name}_temperature.png'))
            graph_files.append(Visualizer.save_line_chart(analytics['rain_probability'], list(range(len(analytics['rain_probability']))), '7-Day Rain Probability', f'{city_name}_rain.png'))
            ReportGenerator.generate_report(city_name, weather)
        else:
            messages.error(request, 'Please enter a valid city name.')
    else:
        form = CitySearchForm()
    return render(request, 'weather_app/index.html', {
        'form': form,
        'weather': weather,
        'graphs': graph_files,
        'preset_cities': PRESET_CITIES,
    })

def dashboard(request):
    return render(request, 'weather_app/dashboard.html', {'preset_cities': PRESET_CITIES})

def reports(request):
    return render(request, 'weather_app/reports.html', {'preset_cities': PRESET_CITIES})

def export_json(request):
    if request.method == 'POST':
        city_name = request.POST.get('city_name', 'Pune')
        result = WeatherFetcher.fetch_weather(city_name)
        return redirect('weather_app:reports')
    return redirect('weather_app:index')
