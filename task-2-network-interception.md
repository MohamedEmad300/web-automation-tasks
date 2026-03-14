# Task 2: Network Interception

## Description
Using Python Playwright, navigate to https://cd.captchaaiplus.com/turnstile.html and immediately intercept/block the Cloudflare Turnstile widget from loading while capturing its configuration parameters (sitekey, pageaction, cdata, pagedata). Then inject a valid pre-obtained token (from Task 1) directly into the page and submit the form to get "Success! Verified" — without triggering the widget at all.

## To Do
- [ ] Set up Playwright request interception to block the Turnstile script from loading
- [ ] Capture Turnstile configuration parameters from the intercepted request:
  - [ ] Sitekey
  - [ ] Pageaction
  - [ ] cdata
  - [ ] pagedata
- [ ] Obtain a valid token from Task 1 (do NOT press Submit on that instance — tokens are single-use)
- [ ] Inject the captured token into the page's Turnstile response field via JavaScript
- [ ] Click the Submit button and confirm "Success! Verified" message appears
- [ ] Record a video showing:
  - [ ] Turnstile widget does not load
  - [ ] Token is injected
  - [ ] Form submits successfully with "Success! Verified"
