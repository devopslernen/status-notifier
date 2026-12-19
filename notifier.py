import argparse
import os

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
    parser = argparse.ArgumentParser()
    parser.add_argument("title")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    title = args.title.strip()
    if not title:
        raise SystemExit("usage: notifier.py <incident title>")
    if args.dry_run:
        print(f"dry run: {title} ({STATUS_URL})")
    else:
        post_incident(title)
