# Secure Helpdesk Ticketing System

Helpdesk ticket app built with Flask and SQLite.

## Features

- Register, login, logout
- Users can create, view, edit and delete their own tickets
- Admins can view all tickets, set status Open or Closed, delete any ticket
- Admins can manage user roles at `/admin/users`
- Password hashing, sessions, SQL placeholders, ownership checks (403), XSS auto-escape

## Layout

```
├── app.py
├── helpdesk/
├── docs/
│   ├── evidence/
│   ├── sast/
│   └── security-features.md
├── requirements.txt
└── instance/
```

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

http://127.0.0.1:5000/

## Security tests

| Check | Result | File |
|-------|--------|------|
| Ownership | Other user gets 403 | `docs/evidence/27-bob-403-edit-others-ticket.png` |
| XSS | Script shown as text | `docs/evidence/23-xss-escaped-as-text.png` |
| Login required | `/create` redirects to login | `docs/evidence/31-logout-create-redirects-login.png` |

More: [docs/evidence/helpdesk-test-results-2026-12-04.md](docs/evidence/helpdesk-test-results-2026-12-04.md)

## SAST

Bandit scan on `helpdesk/` (4 Dec 2026). One Low finding: `SECRET_KEY='dev'`.  
See [docs/sast/](docs/sast/README.md)

## Docs

- [Security features](docs/security-features.md)
- [Test evidence](docs/evidence/README.md)
- [SAST](docs/sast/README.md)
