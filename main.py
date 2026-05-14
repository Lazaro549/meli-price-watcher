"""
meli-price-watcher — main entry point
Usage:
  python main.py          # run once and exit
  python main.py --loop   # run on a schedule (interval from config)
  python main.py --history MLA123456789  # print price history for an item
"""

import json
import sys
import time
from pathlib import Path

# Fix for Windows cp1252 terminals that can't encode emojis
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

from watcher import run_all
from storage import get_history, get_all_items

CONFIG_FILE = "config.json"


def load_config() -> dict:
    if not Path(CONFIG_FILE).exists():
        print(f"[ERROR] {CONFIG_FILE} not found. Copy config.example.json -> config.json and fill in your details.")
        sys.exit(1)
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def print_history(item_id: str) -> None:
    history = get_history(item_id)
    if not history:
        print(f"No history for {item_id}")
        return
    print(f"\nPrice history for {item_id}:")
    for entry in history:
        print(f"  {entry['timestamp']}  ->  {entry['price']:,.2f}")


def print_all_history() -> None:
    data = get_all_items()
    for item_id, info in data.items():
        print(f"\n{item_id} -- {info['title']}")
        for entry in info["history"][-5:]:  # last 5 records
            print(f"  {entry['timestamp']}  ->  {entry['price']:,.2f}")


def main() -> None:
    args = sys.argv[1:]

    if "--history" in args:
        idx = args.index("--history")
        if idx + 1 < len(args):
            print_history(args[idx + 1])
        else:
            print_all_history()
        return

    config = load_config()

    if "--loop" in args:
        interval = config.get("check_interval_minutes", 60) * 60
        print(f"[LOOP] Checking every {config.get('check_interval_minutes', 60)} minutes.")
        while True:
            run_all(config)
            print(f"[SLEEP] Next check in {interval // 60} minutes...")
            time.sleep(interval)
    else:
        run_all(config)


if __name__ == "__main__":
    main()
