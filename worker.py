import signal
import sys
import time
from datetime import datetime, timezone

running = True

def stop_worker(signum, frame):
    global running
    print(f"[{datetime.now(timezone.utc).isoformat()}] Shutdown signal received.", flush=True)
    running = False

signal.signal(signal.SIGTERM, stop_worker)
signal.signal(signal.SIGINT, stop_worker)

print("Deploy Hatch Python background worker started.", flush=True)

heartbeat = 0
while running:
    heartbeat += 1
    print(
        f"[{datetime.now(timezone.utc).isoformat()}] heartbeat={heartbeat} status=healthy",
        flush=True,
    )
    time.sleep(15)

print("Deploy Hatch Python background worker stopped cleanly.", flush=True)
sys.exit(0)
