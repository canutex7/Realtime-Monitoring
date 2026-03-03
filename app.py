from flask import Flask, render_template, jsonify
import psutil
import random
from datetime import datetime
from collections import deque

app = Flask(__name__)

MAX_POINTS = 30
history = {
    'timestamps':  deque(maxlen=MAX_POINTS),
    'cpu':         deque(maxlen=MAX_POINTS),
    'memory':      deque(maxlen=MAX_POINTS),
    'temperature': deque(maxlen=MAX_POINTS),
    'humidity':    deque(maxlen=MAX_POINTS),
}

_sensor = {'temp': 22.0, 'humidity': 55.0, 'pressure': 1013.0}

def simulate_iot():
    _sensor['temp']     = max(15, min(40, _sensor['temp']     + random.uniform(-0.5, 0.5)))
    _sensor['humidity'] = max(30, min(90, _sensor['humidity'] + random.uniform(-1.0, 1.0)))
    _sensor['pressure'] = max(990, min(1030, _sensor['pressure'] + random.uniform(-0.3, 0.3)))
    return {
        'temperature': round(_sensor['temp'], 1),
        'humidity':    round(_sensor['humidity'], 1),
        'pressure':    round(_sensor['pressure'], 1),
    }

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/metrics')
def metrics():
    now  = datetime.now().strftime('%H:%M:%S')
    cpu  = psutil.cpu_percent(interval=0.1)
    mem  = psutil.virtual_memory().percent
    iot  = simulate_iot()
    disk = psutil.disk_usage('/').percent
    net  = psutil.net_io_counters()
    bat  = psutil.sensors_battery()

    history['timestamps'].append(now)
    history['cpu'].append(cpu)
    history['memory'].append(mem)
    history['temperature'].append(iot['temperature'])
    history['humidity'].append(iot['humidity'])

    return jsonify({
        'timestamp': now,
        'system': {
            'cpu': cpu, 'memory': mem, 'disk': disk,
            'battery': bat.percent if bat else None,
        },
        'iot': iot,
        'history': {
            'labels':      list(history['timestamps']),
            'cpu':         list(history['cpu']),
            'memory':      list(history['memory']),
            'temperature': list(history['temperature']),
            'humidity':    list(history['humidity']),
        },
        'network': {
            'bytes_sent': round(net.bytes_sent / 1024 / 1024, 2),
            'bytes_recv': round(net.bytes_recv / 1024 / 1024, 2),
        }
    })

@app.route('/api/alerts')
def alerts():
    cpu  = psutil.cpu_percent(interval=0.1)
    mem  = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent
    iot  = simulate_iot()
    alerts_list = []
    if cpu > 80:
        alerts_list.append({'level': 'critical', 'msg': f'CPU critical: {cpu}%'})
    elif cpu > 60:
        alerts_list.append({'level': 'warning', 'msg': f'CPU high: {cpu}%'})
    if mem > 85:
        alerts_list.append({'level': 'critical', 'msg': f'Memory critical: {mem}%'})
    if disk > 90:
        alerts_list.append({'level': 'critical', 'msg': f'Disk almost full: {disk}%'})
    if iot['temperature'] > 35:
        alerts_list.append({'level': 'warning', 'msg': f'High temp: {iot["temperature"]}C'})
    if iot['humidity'] > 80:
        alerts_list.append({'level': 'warning', 'msg': f'High humidity: {iot["humidity"]}%'})
    return jsonify({'alerts': alerts_list, 'count': len(alerts_list)})

if __name__ == '__main__':
    app.run(debug=True, port=5001)
