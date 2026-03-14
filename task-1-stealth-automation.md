# Task 1: Stealth Automation — Cloudflare Turnstile Bypass

## Description
Using Python Playwright, navigate to https://cd.captchaaiplus.com/turnstile.html and solve the Cloudflare Turnstile CAPTCHA without being detected. Submit the form, retrieve the success message, and print the Turnstile token. Must work in both headless and non-headless modes with a ≥60% success rate over 10 attempts.

## To Do
- [ ] Set up Python project with Playwright installed
- [ ] Write script to navigate to the Turnstile page
- [ ] Implement CAPTCHA solving logic (stealth/bypass approach)
- [ ] Extract and print the Turnstile token after successful verification
- [ ] Click Submit and confirm the success message appears
- [ ] Run in headless=False mode and verify it works
- [ ] Run in headless=True mode and verify it works
- [ ] Wrap the flow in a retry loop (10 attempts)
- [ ] Track and report the final success rate (must be ≥60%)
- [ ] Screen record a video of all 10 attempts showing the success rate
