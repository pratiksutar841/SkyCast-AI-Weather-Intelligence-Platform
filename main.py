from src.weather_fetcher import get_weather_data
from src.weather_processor import process_weather_data
from src.alert_engine import generate_alerts
from src.report_generator import save_reports
from src.visualizer import generate_charts
from src.simulation import generate_simulated_weather

print("\n========================================")
print(" WEATHER FORECAST & ALERT APPLICATION ")
print("========================================\n")

print("Select Mode:")
print("1. Live Weather API Mode")
print("2. Offline Simulation Mode")

choice = input("\nEnter Choice (1 or 2): ")

try:

    # =====================================================
    # LIVE API MODE
    # =====================================================

    if choice == "1":

        city = input("\nEnter City Name: ")

        print("\nFetching Live Weather Data...\n")

        weather_data = get_weather_data(city)

        processed_data = process_weather_data(weather_data)

    # =====================================================
    # SIMULATION MODE
    # =====================================================

    elif choice == "2":

        print("\nRunning Offline Weather Simulation...\n")

        processed_data = generate_simulated_weather()

    else:
        print("\nInvalid Choice")
        exit()

    # =====================================================
    # ALERT GENERATION
    # =====================================================

    alerts = generate_alerts(processed_data)

    # =====================================================
    # REPORT GENERATION
    # =====================================================

    save_reports(processed_data, alerts)

    # =====================================================
    # CHART GENERATION
    # =====================================================

    generate_charts(processed_data, alerts)

    # =====================================================
    # DISPLAY WEATHER SUMMARY
    # =====================================================

    print("\n========================================")
    print(" WEATHER SUMMARY ")
    print("========================================\n")

    print(f"City          : {processed_data['city']}")
    print(f"Temperature   : {processed_data['temperature']} °C")
    print(f"Humidity      : {processed_data['humidity']} %")
    print(f"Wind Speed    : {processed_data['wind_speed']} km/h")

    # =====================================================
    # ALERT DISPLAY
    # =====================================================

    print("\n========================================")
    print(" ALERTS ")
    print("========================================\n")

    if alerts:

        for alert in alerts:
            print(f"⚠️ {alert}")

    else:
        print("✅ No Active Alerts")

    print("\n========================================")
    print(" FILES GENERATED ")
    print("========================================\n")

    print("✅ CSV Reports")
    print("✅ JSON Reports")
    print("✅ Temperature Charts")
    print("✅ Rain Probability Charts")
    print("✅ Humidity Charts")
    print("✅ Combined Weather Dashboard")
    print("✅ Forecast Heatmaps")
    print("✅ Alert Summary Graphs")

    print("\nCheck outputs/charts folder.\n")

except Exception as e:

    print("\n========================================")
    print(" ERROR ")
    print("========================================\n")

    print(f"Error: {e}")