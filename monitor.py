import time, yaml
import psutil
from db import insert_metric, insert_incident, insert_action
from actions import is_service_active, restart_service, cleanup_path

cfg = yaml.safe_load(open("config.yaml"))

def sample_metrics():
    return {
        "ts": time.time(),
        "cpu": psutil.cpu_percent(interval=1),
        "ram": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent
    }

def do_one_cycle():
    m = sample_metrics()
    insert_metric(m)

    for s in cfg['services']:
        if not is_service_active(s):
            iid = insert_incident({"ts": m['ts'], "type":"service_down", "detail":s})
            ok = restart_service(s)
            insert_action({"ts": time.time(), "incident_id": iid, "action":"restart", "result": str(ok)})

    if m['disk'] > cfg['thresholds']['disk_percent']:
        iid = insert_incident({"ts": m['ts'], "type":"disk_high", "detail": f"{m['disk']}%"})
        removed = cleanup_path(cfg['disk_cleanup_paths'][0])
        insert_action({"ts": time.time(), "incident_id": iid, "action":"cleanup", "result": f"removed {removed}"})

if __name__ == "__main__":
    while True:
        do_one_cycle()
        time.sleep(cfg['poll_interval_seconds'])
