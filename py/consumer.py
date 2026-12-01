import json
import time 
from collections import defaultdict
IN_FILE = 'events.jsonl'

def follow(file_obj):
    file_obj.seek(0,2)
    while True:
        line = file_obj.readline()
        if not line:
            time.sleep(0.1)
            continue
        yield line

counts=defaultdict(int)
total=0
bad_json=0
MAX_EVENTS=100
with open(IN_FILE, 'r',encoding='utf-8') as f:
    for line in follow(f):
        line=line.strip()
        if not line:
            continue
        try:
            event=json.loads(line)
        except json.JSONDecodeError:
            bad_json+=1
            continue
        sensor_id=event.get('sensor_id','unknown')
        counts[sensor_id]+=1
        total+=1
        if total%20==0:
            print(f"Processed {total} events so far...")
        if total>=MAX_EVENTS:
            print("Reached maximum event limit. Stopping.")
            break