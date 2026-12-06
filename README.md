# Secure Helpdesk Ticketing System

Minimal Flask starter.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app init-db
```

Seed admin after init-db: **admin / admin**

## Run

```bash
flask --app app run
```

## Security

See [docs/security-features.md](docs/security-features.md) for ownership checks, XSS defence, login protection, and related controls.
