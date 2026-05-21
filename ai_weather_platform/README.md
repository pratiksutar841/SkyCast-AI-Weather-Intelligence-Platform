# SkyCast AI – Weather Intelligence & Forecast Analytics Platform

A production-ready Django application for real-time weather forecasting, climate analytics, intelligent alerts, multi-city monitoring, automated dashboards, visualizations, JSON exporting, and report generation.

## Tech Stack
- Python 3.11
- Django
- Django REST Framework
- Requests
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Bootstrap 5
- Chart.js
- Font Awesome

## Installation
1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/Scripts/activate   # Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Configure environment variables in `.env`.
4. Run migrations:
   ```bash
   python manage.py migrate
   ```
5. Start the development server:
   ```bash
   python manage.py runserver
   ```

## API Endpoints
- `/api/weather/`
- `/api/forecast/`
- `/api/alerts/`
- `/api/reports/`

## Output Files
- `outputs/charts/`
- `outputs/json/`
- `outputs/reports/`

## Notes
This app includes a modular service layer, reusable Django apps, REST API integration, production-ready settings, and automatic dashboard/report generation.
