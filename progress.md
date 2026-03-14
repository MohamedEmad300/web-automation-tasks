# Technical Assessment — Progress & Experiments

## Overview

This repository contains work on a Python automation/crawling technical assessment. It is divided into 4 tasks covering stealth browser automation, network interception, DOM scraping, and system architecture design.

---

## Task 1: Stealth Automation (Cloudflare Turnstile Bypass)

**Goal:** Navigate to `https://cd.captchaaiplus.com/turnstile.html`, bypass Cloudflare Turnstile, submit the form, and achieve ≥60% success rate over 10 attempts in both headed and headless modes.

### Experiments

#### Attempt 1 — `playwright-stealth` + Chromium
- Applied `playwright-stealth` (v2.0.2) patches to hide `navigator.webdriver`, spoof navigator properties, canvas, WebGL etc.
- Used `--disable-blink-features=AutomationControlled` launch arg.
- **Result:** Turnstile widget rendered (checkbox appeared) but verification consistently failed — Cloudflare detected residual automation signals in Chromium's TLS fingerprint (JA3/JA4) and browser entropy.

#### Attempt 2 — Switch to Camoufox (Firefox-based)
- Switched to **Camoufox** (`camoufox==0.4.11`), a patched Firefox binary built specifically for undetected automation.
- Camoufox provides: different TLS fingerprint, built-in canvas/WebGL randomisation, `humanize=True` for realistic mouse/timing behaviour, no `navigator.webdriver` leaks.
- Playwright is used as the API layer — `AsyncCamoufox` returns a standard Playwright `Browser` object.
- **Windows Store Python workaround:** Windows Store Python uses UWP filesystem virtualisation. The camoufox binary was written to `AppData\Local\Packages\...\LocalCache\Local\camoufox\...` but `platformdirs.user_cache_dir()` returned the virtual path which Playwright's Node.js runtime could not resolve. Fixed by monkey-patching `camoufox.pkgman.get_path` at import time to return the real path.
- **Result:** Browser launches and navigates successfully. Testing in progress.

### Key Findings
- Cloudflare Turnstile's challenge iframe is NOT accessible via `document.querySelectorAll('iframe')` — it is only accessible via Playwright's `page.frames` list.
- The checkbox interaction requires clicking at `(x=25, y=frame_height/2)` within the challenge iframe's `body` bounding box.
- `humanize=True` in Camoufox simulates realistic mouse movement curves before clicks.

### Files
| File | Description |
|------|-------------|
| `task-1/stealth_patches.py` | Camoufox browser factory + Windows Store Python path fix |
| `task-1/task1.py` | Main script — 10 attempts, headed or headless, ≥60% success target |

### Current Status
- [x] `playwright-stealth` installed and tested
- [x] `camoufox` installed and binary downloaded
- [x] Windows Store Python path issue resolved
- [x] Browser launches and navigates to target URL
- [ ] Verify Turnstile token is obtained after checkbox click with Camoufox
- [ ] Run full 10-attempt headed trial
- [ ] Run full 10-attempt headless trial

---

## Task 2: Network Interception

**Goal:** Block the Turnstile script from loading entirely, capture its config params (sitekey, pageaction, cdata, pagedata), inject a pre-obtained token, and submit the form to get "Success! Verified" — without triggering the widget.

### Plan
1. Use `page.route()` to intercept and abort `challenges.cloudflare.com/turnstile/**`
2. Capture Turnstile config from the `data-*` attributes on the `.cf-turnstile` div
3. Inject a valid token (from Task 1) into `[name="cf-turnstile-response"]` via `page.evaluate()`
4. Click Submit and verify "Success! Verified"

**Known config from page inspection:**
- `sitekey`: `0x4AAAAAAB4f8DxT2p1q1sgQ`
- Form endpoint: `turnstile-verify.php` (POST)

### Current Status
- [ ] Not started — depends on Task 1 producing a valid token

---

## Task 3: DOM Scraping

**Goal:** Scrape `https://egypt.blsspainglobal.com/Global/CaptchaPublic/GenerateCaptcha?...` — distinguish 9 humanly-visible images from 100+ total DOM images, and filter visible text instructions.

### Plan
1. Load page with Playwright
2. Scrape ALL images → base64 → `allimages.json`
3. For each image, evaluate visibility: `display != none`, `visibility != hidden`, `opacity > 0`, `offsetWidth > 0`, `offsetHeight > 0`, not off-screen
4. Save 9 visible images → `visible_images_only.json`
5. Filter visible text nodes similarly

### Current Status
- [ ] Not started

---

## Task 4: System Architecture Diagram

**Goal:** Design a distributed web crawling/automation platform with RabbitMQ, scalable workers, SQL DB, monitoring stack, and failover mechanisms.

### Plan
- Use Mermaid for the diagram (embeddable in Markdown)
- Components: RabbitMQ (exchanges + dead-letter queues), Worker Pool (horizontal scaling), PostgreSQL (job/result schema), Prometheus + Grafana (monitoring), Redis (rate limiting/deduplication)
- Failover: dead-letter queues, worker restart policies, DB replication

### Current Status
- [ ] Not started

---

## Environment

| Tool | Version |
|------|---------|
| Python | 3.12 (Windows Store) |
| playwright | 1.58.0 |
| playwright-stealth | 2.0.2 |
| camoufox | 0.4.11 |
| OS | Windows 11 Enterprise |

---

## Repository Structure

```
.
├── progress.md                      ← this file
├── task-1-stealth-automation.md     ← Task 1 spec
├── task-2-network-interception.md   ← Task 2 spec
├── task-3-dom-scraping.md           ← Task 3 spec
├── task-4-system-diagram.md         ← Task 4 spec
└── task-1/
    ├── stealth_patches.py           ← Camoufox browser factory
    └── task1.py                     ← Task 1 main script
```
