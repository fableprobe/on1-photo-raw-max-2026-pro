# ON1 Photo RAW MAX 2026 (v3.0.7) — Portable Workspace Helper (build 26b4450a)
import json
import os
import platform

APP_METADATA = {
    "name": "ON1 Photo RAW MAX 2026",
    "version": "v3.0.7",
    "build_id": "26b4450a",
    "arch": platform.machine(),
    "portable_mode": True,
}

def verify_environment() -> bool:
    return os.name == "nt" and APP_METADATA["portable_mode"]
