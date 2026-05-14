"""
MercadoLibre API client.
Docs: https://developers.mercadolibre.com.ar/es_ar/items-y-busquedas
"""

import requests
from typing import Optional

BASE_URL = "https://api.mercadolibre.com"
HEADERS = {"User-Agent": "meli-price-watcher/1.0 (github.com/Lazaro549)"}


def get_item(item_id: str) -> Optional[dict]:
    """Fetch item data from the MeLi public API. No authentication required."""
    url = f"{BASE_URL}/items/{item_id}"
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Failed to fetch {item_id}: {e}")
        return None


def extract_price_info(item: dict) -> dict:
    """Extract relevant price fields from a raw item response."""
    return {
        "id": item.get("id"),
        "title": item.get("title"),
        "price": item.get("price"),
        "original_price": item.get("original_price"),
        "currency_id": item.get("currency_id", "ARS"),
        "condition": item.get("condition"),
        "available_quantity": item.get("available_quantity"),
        "permalink": item.get("permalink"),
        "thumbnail": item.get("thumbnail"),
        "seller_id": item.get("seller_id"),
    }


def search_items(query: str, site_id: str = "MLA", limit: int = 5) -> list[dict]:
    """Search items by keyword. Returns a simplified list."""
    url = f"{BASE_URL}/sites/{site_id}/search"
    params = {"q": query, "limit": limit}
    try:
        response = requests.get(url, params=params, headers=HEADERS, timeout=10)
        response.raise_for_status()
        results = response.json().get("results", [])
        return [extract_price_info(item) for item in results]
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Search failed: {e}")
        return []
