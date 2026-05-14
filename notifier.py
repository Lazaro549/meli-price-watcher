"""
Email notifications via SMTP (Gmail, Outlook, etc.)
Configure credentials in config.json → email section.
"""

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText


def send_alert(
    smtp_host: str,
    smtp_port: int,
    sender: str,
    password: str,
    recipients: list[str],
    item_id: str,
    title: str,
    old_price: float | None,
    new_price: float,
    threshold: float,
    currency: str,
    permalink: str,
) -> bool:
    """Send a price-drop alert email. Returns True on success."""

    drop_pct = ""
    if old_price and old_price > 0:
        pct = ((old_price - new_price) / old_price) * 100
        drop_pct = f" (↓ {pct:.1f}%)"

    subject = f"💸 Price dropped: {title[:60]}"

    html = f"""
    <html><body style="font-family:Arial,sans-serif;max-width:600px;margin:auto;">
      <h2 style="color:#3483fa;">🛒 Price Alert — MeLi Watcher</h2>
      <p><strong>{title}</strong></p>
      <table style="width:100%;border-collapse:collapse;">
        <tr>
          <td style="padding:8px;background:#f5f5f5;">Current price</td>
          <td style="padding:8px;color:#00a650;font-size:1.4em;font-weight:bold;">
            {currency} {new_price:,.2f}{drop_pct}
          </td>
        </tr>
        {'<tr><td style="padding:8px;">Previous price</td><td style="padding:8px;text-decoration:line-through;color:#999;">' + currency + ' ' + f'{old_price:,.2f}' + '</td></tr>' if old_price else ''}
        <tr>
          <td style="padding:8px;background:#f5f5f5;">Your threshold</td>
          <td style="padding:8px;">{currency} {threshold:,.2f}</td>
        </tr>
        <tr>
          <td style="padding:8px;background:#f5f5f5;">Product ID</td>
          <td style="padding:8px;">{item_id}</td>
        </tr>
      </table>
      <br>
      <a href="{permalink}" style="
        background:#3483fa;color:white;padding:12px 24px;
        text-decoration:none;border-radius:4px;display:inline-block;">
        View on Mercado Libre →
      </a>
      <p style="color:#999;font-size:0.8em;margin-top:24px;">
        Sent by meli-price-watcher · github.com/Lazaro549
      </p>
    </body></html>
    """

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = ", ".join(recipients)
    msg.attach(MIMEText(html, "html", "utf-8"))

    try:
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.ehlo()
            server.starttls()
            server.login(sender, password)
            server.sendmail(sender, recipients, msg.as_string())
        print(f"[EMAIL] Alert sent to {recipients}")
        return True
    except smtplib.SMTPException as e:
        print(f"[ERROR] Failed to send email: {e}")
        return False
