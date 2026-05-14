"""
Core price-watching logic.
Checks each watched item against its threshold and sends an email if the price dropped.
"""

from meli_api import get_item, extract_price_info
from storage import record_price, get_last_price
from notifier import send_alert


def check_item(item_cfg: dict, email_cfg: dict) -> None:
    """
    item_cfg keys:
      id             -- MeLi item ID, e.g. "MLA123456789"
      threshold      -- send alert when price <= this value
      alert_on_drop  -- also alert on any price drop vs previous check (bool, optional)

    email_cfg keys: smtp_host, smtp_port, sender, password, recipients
    """
    item_id = item_cfg["id"]
    threshold = item_cfg["threshold"]
    alert_on_drop = item_cfg.get("alert_on_drop", False)

    raw = get_item(item_id)
    if not raw:
        return

    info = extract_price_info(raw)
    price = info["price"]
    title = info["title"]
    currency = info["currency_id"]
    permalink = info["permalink"]

    if price is None:
        print(f"[SKIP] {item_id} -- no price available (possibly out of stock)")
        return

    old_price = get_last_price(item_id)
    record_price(item_id, price, title)

    print(f"[CHECK] {title[:50]} | {currency} {price:,.2f} | threshold: {threshold:,.2f}")

    should_alert = False

    if price <= threshold:
        print(f"  [OK] Below threshold! Sending alert.")
        should_alert = True
    elif alert_on_drop and old_price and price < old_price:
        print(f"  [DROP] Price dropped from {old_price:,.2f} -> {price:,.2f}. Sending alert.")
        should_alert = True
    else:
        print(f"  [--] No alert needed.")

    if should_alert:
        send_alert(
            smtp_host=email_cfg["smtp_host"],
            smtp_port=email_cfg["smtp_port"],
            sender=email_cfg["sender"],
            password=email_cfg["password"],
            recipients=email_cfg["recipients"],
            item_id=item_id,
            title=title,
            old_price=old_price,
            new_price=price,
            threshold=threshold,
            currency=currency,
            permalink=permalink,
        )


def run_all(config: dict) -> None:
    """Run the watcher for all items in the config."""
    email_cfg = config["email"]
    items = config.get("items", [])
    print(f"\n[START] Checking {len(items)} item(s)...\n")
    for item_cfg in items:
        check_item(item_cfg, email_cfg)
    print("\n[DONE]\n")
