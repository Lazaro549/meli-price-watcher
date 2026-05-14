# meli-price-watcher 🛒

Monitor MercadoLibre product prices and receive email alerts when they drop below your threshold.

## Setup

```bash
# 1. Clone and install dependencies
pip install -r requirements.txt

# 2. Configure
cp config.example.json config.json
# Edit config.json with your email credentials and the items you want to track
```

### Gmail — App Password

To use Gmail, you need an **App Password** (not your regular password):
1. Enable 2FA on your Google account
2. Go to: Google Account → Security → App Passwords
3. Generate one for "Mail" and paste it into `config.json → email.password`

## Usage

```bash
# Check once and exit
python main.py

# Loop automatically (uses check_interval_minutes from config)
python main.py --loop

# View saved price history
python main.py --history              # all items
python main.py --history MLA123456   # specific item
```

## How to find a product ID

The ID is in the URL of any MeLi product listing:
```
https://www.mercadolibre.com.ar/.../_JM#MLA123456789
                                              ^^^^^^^^^ this is the ID
```

## Project structure

```
meli-price-watcher/
├── main.py              # Entry point + scheduler
├── watcher.py           # Check logic and alert triggers
├── meli_api.py          # MercadoLibre public API client
├── notifier.py          # SMTP email notifications
├── storage.py           # Local JSON price history
├── config.example.json  # Configuration template
├── requirements.txt
└── price_history.json   # Auto-generated at runtime
```

## Config options

| Field | Description |
|---|---|
| `check_interval_minutes` | How often to check in `--loop` mode |
| `email.smtp_host` | SMTP server (e.g. `smtp.gmail.com`) |
| `email.smtp_port` | SMTP port (587 for TLS) |
| `items[].id` | MeLi product ID |
| `items[].threshold` | Price threshold — alert when `price <= threshold` |
| `items[].alert_on_drop` | Also alert on any price drop vs the previous check |

## Suggested next steps

- [ ] Web dashboard with price history charts (Chart.js)
- [ ] Deploy on AWS Lambda + EventBridge to run without a dedicated server
- [ ] Multi-country support (MLA=AR, MLB=BR, MLM=MX...)
- [ ] Telegram notifications in addition to email

## Donations

If you'd like to support this project:

- **ARS (Argentina)**  
  Alias: `lazaro.503.alaba.mp`

- **USD (Argentina only, local transfers)**  
  Alias: `ahogada.duras.foca`
