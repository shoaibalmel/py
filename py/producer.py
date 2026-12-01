import random
import time
import json
from datetime import datetime,timezone

sensors = ['sensor_1', 'sensor_2', 'sensor_3', 'sensor_4', 'sensor_5']
OUT_FILE = 'sensor_data.jsonl'

def iso_utc_now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00', 'Z')

def make_event(sensor_id,seq):
    temp_c = round(random.uniform(20.0, 30.0), 2)
    hum= round(random.uniform(30.0, 90.0), 2)
    return {
        'sensor_id': sensor_id,
        'timestamp': iso_utc_now(),
        'temperature_c': temp_c,
        'humidity': hum,
        'seq': seq
    }
total_events = 1000
delay_seconds = 0.1
seq=1
with open(OUT_FILE,'a',encoding='utf-8') as f:
    for i in range(total_events):
        sensor_id = random.choice(sensors)
        event = make_event(sensor_id,seq)
        f.write(json.dumps(event) + '\n')
        f.flush()
        seq+=1
        time.sleep(delay_seconds)
print(f"Wrote {total_events} events to {OUT_FILE}")