# SAST — Bandit (4 December 2026)

Tool: Bandit  
Target: `helpdesk/`

```bash
source .venv/bin/activate
pip install bandit
bandit -r helpdesk -f txt  -o docs/sast/bandit-report.txt
bandit -r helpdesk -f html -o docs/sast/bandit-report.html
bandit -r helpdesk -f json -o docs/sast/bandit-report.json
```

## Summary

| Severity | Count |
|----------|-------|
| High | 0 |
| Medium | 0 |
| Low | 1 |

Finding: B106 — `SECRET_KEY='dev'` in `helpdesk/__init__.py`  
Note: used for local testing only. Production should use an environment variable.

## Files

Reports: `bandit-report.txt`, `bandit-report.html`, `bandit-report.json`, `bandit-console.txt`  
Screenshots: `01-bandit-html-report.png`, `02-bandit-text-report.png`, `03-bandit-console-summary.png`, `04-sast-folder-contents.png`
