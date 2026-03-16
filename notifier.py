import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = os.environ.get("API_TOKEN")
STATUS_URL = "https://status.example.com/api/v1/incidents"


def post_incident(title):
    if not API_TOKEN:
        raise SystemExit("API_TOKEN is not set; add it to .env (see .env.example)")
    resp = requests.post(
        STATUS_URL,
        json={"title": title},
        headers={"Authorization": f"Bearer {API_TOKEN}"},
        timeout=10,
    )
    resp.raise_for_status()
    print("posted:", title)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not sys.argv[1].strip():
        raise SystemExit("usage: notifier.py <incident title>")
    post_incident(sys.argv[1].strip())
