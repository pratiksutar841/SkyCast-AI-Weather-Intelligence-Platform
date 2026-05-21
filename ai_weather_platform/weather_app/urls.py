from django.urls import path
from . import views

app_name = 'weather_app'

urlpatterns = [
    path('', views.index, name='index'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('reports/', views.reports, name='reports'),
    path('export/json/', views.export_json, name='export_json'),
]
