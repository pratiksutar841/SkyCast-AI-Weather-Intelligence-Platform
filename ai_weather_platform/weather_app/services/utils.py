import os
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent.parent
OUTPUT_DIR = BASE_DIR / 'outputs'
CHART_DIR = OUTPUT_DIR / 'charts'
JSON_DIR = OUTPUT_DIR / 'json'
REPORT_DIR = OUTPUT_DIR / 'reports'

for path in (CHART_DIR, JSON_DIR, REPORT_DIR):
    os.makedirs(path, exist_ok=True)

def format_datetime(timestamp):
    if timestamp is None:
        return None
    return timestamp.strftime('%Y-%m-%d %H:%M:%S')

def save_json(filename, payload):
    path = JSON_DIR / filename
    with open(path, 'w', encoding='utf-8') as handle:
        import json
        json.dump(payload, handle, indent=2, default=str)
    return str(path)

def save_text(filename, content):
    path = REPORT_DIR / filename
    with open(path, 'w', encoding='utf-8') as handle:
        handle.write(content)
    return str(path)
