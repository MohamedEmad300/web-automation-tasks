# Task 3: DOM Scraping Assessment

## Description
Write a Python automation script that opens a specific URL (the "Click Here" link from the assessment PDF) and intelligently scrapes its content. The page contains 100+ images and 100+ text instructions, but only a subset are visible to a human user. The script must distinguish between all DOM elements and only the humanly-visible ones.

## To Do
- [ ] Target URL: https://egypt.blsspainglobal.com/Global/CaptchaPublic/GenerateCaptcha?data=4CDiA9odF2%2b%2bsWCkAU8htqZkgDyUa5SR6waINtJfg1ThGb6rPIIpxNjefP9UkAaSp%2fGsNNuJJi5Zt1nbVACkDRusgqfb418%2bScFkcoa1F0I%3d
- [ ] Set up Playwright (or requests + BeautifulSoup) to open the target URL
- [ ] Scrape ALL images on the page (100+):
  - [ ] Fetch each image and encode it as base64
  - [ ] Save all results to `allimages.json`
- [ ] Scrape only the 9 humanly-visible images:
  - [ ] Detect visibility (e.g. check CSS: display, visibility, opacity, dimensions, off-screen position)
  - [ ] Encode each visible image as base64
  - [ ] Save results to `visible_images_only.json`
- [ ] Scrape only the humanly-visible text instructions (from 100+ total):
  - [ ] Filter out hidden text (hidden via CSS, aria-hidden, zero dimensions, etc.)
  - [ ] Print or save the visible instructions
- [ ] Test and verify counts match expectations (9 visible images, correct visible text)
