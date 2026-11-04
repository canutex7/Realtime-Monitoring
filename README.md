# Real-time Monitoring Application

A real-time system and IoT monitoring dashboard built with Python and Flask.
Displays live CPU, memory, disk, and simulated IoT sensor data with auto-refreshing charts.

## Features
- Live CPU and Memory charts (updates every 2 seconds)
- IoT sensor simulation (temperature, humidity, pressure)
- Automatic alerts when thresholds are exceeded
- Network traffic monitoring
- 30-second rolling history graphs

## Tech Stack
- Backend: Python, Flask, psutil
- Frontend: HTML, CSS, JavaScript, Chart.js
- Data: Real system metrics and simulated IoT sensors

## Run It

```bash
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5001 in your browser.

## Project Structure

```
realtime-monitoring/
├── app.py
├── requirements.txt
├── README.md
└── templates/
    └── dashboard.html
```

## Author
Canute Fernandes
GitHub: https://github.com/canutex7
LinkedIn: https://linkedin.com/in/canutef7
