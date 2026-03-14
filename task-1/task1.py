"""
Task 1: Stealth Automation — Cloudflare Turnstile Bypass
=========================================================
Uses Camoufox (patched Firefox via Playwright) to navigate to the Turnstile
demo page, click the checkbox, obtain the token, submit the form, and confirm
the success message.

Usage:
    python task1.py                    # headed mode, 10 attempts
    python task1.py --headless         # headless mode, 10 attempts
    python task1.py --both             # headed then headless (10 each)
"""

import asyncio
import argparse
import sys
import time
from pathlib import Path

from playwright.async_api import TimeoutError as PlaywrightTimeout

sys.path.insert(0, str(Path(__file__).parent))
import stealth_patches

TARGET_URL = "https://cd.captchaaiplus.com/turnstile.html"
ATTEMPTS = 10
TOKEN_MAX_WAIT = 30   # seconds to poll for token after clicking checkbox


async def get_cf_frame(page, timeout: float = 10.0):
    """Wait for the Cloudflare challenge iframe to appear and return it."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        for frame in page.frames:
            if "challenges.cloudflare.com" in frame.url:
                return frame
        await asyncio.sleep(0.3)
    return None


async def solve_once(headless: bool) -> tuple[bool, str | None]:
    """Single attempt: open page, click checkbox, submit, return (success, token)."""
    async with stealth_patches.get_browser(headless=headless) as browser:
        page = await browser.new_page()
        try:
            await page.goto(TARGET_URL, wait_until="domcontentloaded", timeout=30_000)

            # Wait for the Cloudflare iframe
            cf_frame = await get_cf_frame(page, timeout=15.0)
            if not cf_frame:
                print("    [warn] CF frame not found")
                return False, None

            # Get the iframe body bounding box so we can click the checkbox
            body = cf_frame.locator("body")
            box = await body.bounding_box()
            if not box:
                print("    [warn] CF frame body has no bounding box")
                return False, None

            # Checkbox is at ~25px from left, vertically centered in the frame
            await asyncio.sleep(1.0)   # let the widget fully render
            await body.click(position={"x": 25, "y": box["height"] / 2})

            # Poll for the token in the hidden input
            token = None
            deadline = time.time() + TOKEN_MAX_WAIT
            while time.time() < deadline:
                token = await page.evaluate("""() => {
                    const inp = document.querySelector('[name="cf-turnstile-response"]');
                    return inp && inp.value ? inp.value : null;
                }""")
                if token:
                    break
                await asyncio.sleep(0.5)

            if not token:
                return False, None

            # Submit the form
            await page.locator("input[type='submit'], button[type='submit']").first.click()

            # Confirm success message
            try:
                await page.wait_for_selector("text=Success", timeout=10_000)
                return True, token
            except PlaywrightTimeout:
                return False, token

        except Exception as exc:
            print(f"    [error] {exc}")
            return False, None
        finally:
            await page.close()


async def run_attempts(headless: bool):
    mode = "headless" if headless else "headed"
    print(f"\n{'='*60}")
    print(f"  Mode: {mode.upper()}  |  Attempts: {ATTEMPTS}")
    print(f"{'='*60}")

    successes = 0
    tokens = []

    for i in range(1, ATTEMPTS + 1):
        print(f"\n[{i:>2}/{ATTEMPTS}] Attempting ({mode})...")
        success, token = await solve_once(headless=headless)
        if success:
            successes += 1
            tokens.append(token)
            print(f"    SUCCESS  token={token[:40]}...")
        else:
            reason = "no success message" if token else "no token obtained"
            print(f"    FAILED   ({reason})")

        if i < ATTEMPTS:
            await asyncio.sleep(2)

    rate = successes / ATTEMPTS * 100
    print(f"\n{'='*60}")
    print(f"  Results ({mode}): {successes}/{ATTEMPTS} successful  ({rate:.0f}%)")
    if tokens:
        print(f"  Last token: {tokens[-1]}")
    print(f"  {'PASS' if rate >= 60 else 'FAIL'} — target ≥60%")
    print(f"{'='*60}\n")
    return rate


def parse_args():
    p = argparse.ArgumentParser(description="Task 1 — Turnstile bypass via Camoufox")
    group = p.add_mutually_exclusive_group()
    group.add_argument("--headless", action="store_true", help="Run in headless mode only")
    group.add_argument("--both", action="store_true", help="Run headed then headless")
    return p.parse_args()


async def main():
    args = parse_args()
    if args.both:
        await run_attempts(headless=False)
        await run_attempts(headless=True)
    elif args.headless:
        await run_attempts(headless=True)
    else:
        await run_attempts(headless=False)


if __name__ == "__main__":
    asyncio.run(main())
