"""
Local price history stored as JSON.
Each item keeps a list of {timestamp, price} records.
"""

import json
import os
from datetime import datetime

STORAGE_FILE = "price_history.json"


def _load() -> dict:
    if not os.path.exists(STORAGE_FILE):
        return {}
    with open(STORAGE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save(data: dict) -> None:
    with open(STORAGE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def record_price(item_id: str, price: float, title: str) -> None:
    """Append a price snapshot with the current timestamp."""
    data = _load()
    if item_id not in data:
        data[item_id] = {"title": title, "history": []}
    data[item_id]["title"] = title  # keep title updated
    data[item_id]["history"].append({
        "timestamp": datetime.now().isoformat(),
        "price": price,
    })
    _save(data)


def get_last_price(item_id: str) -> float | None:
    """Return the most recently recorded price, or None if no history exists."""
    data = _load()
    history = data.get(item_id, {}).get("history", [])
    if not history:
        return None
    return history[-1]["price"]


def get_history(item_id: str) -> list[dict]:
    """Return full price history list for an item."""
    data = _load()
    return data.get(item_id, {}).get("history", [])


def get_all_items() -> dict:
    """Return full storage data."""
    return _load()
