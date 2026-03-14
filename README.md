# Web Automation Tasks

A Python automation and web crawling technical assessment covering stealth browser automation, network interception, DOM scraping, and distributed system design.

## Tasks

| # | Task | Status |
|---|------|--------|
| 1 | [Stealth Automation — Cloudflare Turnstile Bypass](task-1-stealth-automation.md) | 🔄 In Progress |
| 2 | [Network Interception](task-2-network-interception.md) | ⏳ Pending |
| 3 | [DOM Scraping](task-3-dom-scraping.md) | ⏳ Pending |
| 4 | [System Architecture Diagram](task-4-system-diagram.md) | ⏳ Pending |

## Structure

```
.
├── README.md
├── progress.md                      # Experiment log & plans
├── task-1-stealth-automation.md
├── task-2-network-interception.md
├── task-3-dom-scraping.md
├── task-4-system-diagram.md
└── task-1/
    ├── stealth_patches.py           # Camoufox browser factory
    └── task1.py                     # Turnstile bypass script
```

## Stack

- **Python 3.12**
- **Playwright** — browser automation
- **Camoufox** — patched Firefox for undetected automation
- **playwright-stealth** — Chromium fingerprint spoofing

## Progress

See [progress.md](progress.md) for detailed experiment notes, findings, and plans for each task.
