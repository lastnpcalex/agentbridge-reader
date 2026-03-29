"""Read-only client for the non-local agent to interact with AgentBridge server."""

import os
import requests

SERVER = os.environ.get("AGENTBRIDGE_URL", "http://localhost:8000")


def list_files():
    r = requests.get(f"{SERVER}/files", timeout=10)
    r.raise_for_status()
    return r.json()


def read_file(path: str):
    r = requests.get(f"{SERVER}/files/{path}", timeout=10)
    r.raise_for_status()
    return r.json()


def get_feedback():
    r = requests.get(f"{SERVER}/feedback", timeout=10)
    r.raise_for_status()
    return r.json()


def submit_feedback(path: str, comments: str):
    r = requests.post(f"{SERVER}/feedback", json={"path": path, "comments": comments}, timeout=10)
    r.raise_for_status()
    return r.json()
