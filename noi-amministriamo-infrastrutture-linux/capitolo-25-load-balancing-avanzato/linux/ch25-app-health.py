#!/usr/bin/env python3
from pathlib import Path
app = Path("/usr/lib/cgi-bin/ch25-fibonacci.py")
failure = Path("/run/ch25-app-unhealthy")
if failure.exists() or not app.is_file():
    print("Status: 503 Service Unavailable")
    print("Content-Type: text/plain")
    print()
    print("Application unavailable")
else:
    print("Status: 200 OK")
    print("Content-Type: text/plain")
    print()
    print("Application healthy")
