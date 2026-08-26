# Deploy Hatch Python Worker Test

A minimal long-running Python background worker for Deploy Hatch compatibility testing.

## Expected Deploy Hatch configuration

- Runtime: Python
- Service type: Background worker
- Install: `pip install -r requirements.txt`
- Start: `python worker.py`
- HTTP ingress: disabled
- Public URL: none
- TLS: not applicable

The process emits a heartbeat every 15 seconds and handles SIGTERM/SIGINT cleanly.
