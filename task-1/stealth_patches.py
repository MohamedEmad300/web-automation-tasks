"""
stealth_patches.py
Camoufox-based stealth configuration for Playwright automation.
Camoufox uses a patched Firefox binary with built-in fingerprint spoofing,
making it significantly harder for Cloudflare Turnstile to detect automation.
"""
import os
import camoufox.pkgman as _pkgman

# Windows Store Python uses filesystem virtualisation: the camoufox binary is
# written to the UWP Packages LocalCache, but platformdirs returns the virtual
# %LOCALAPPDATA% path which Playwright's Node.js runtime cannot resolve.
# We patch get_path() once at import time to return the real path.
_REAL_CACHE = (
    r"C:\Users\Moham\AppData\Local\Packages"
    r"\PythonSoftwareFoundation.Python.3.12_qbz5n2kfra8p0"
    r"\LocalCache\Local\camoufox\camoufox\Cache"
)

if os.path.isdir(_REAL_CACHE):
    _original_get_path = _pkgman.get_path

    def _patched_get_path(file: str) -> str:
        return os.path.join(_REAL_CACHE, file)

    _pkgman.get_path = _patched_get_path

from camoufox.async_api import AsyncCamoufox  # noqa: E402

# Viewport to keep consistent
VIEWPORT = {"width": 1280, "height": 720}


def get_browser(headless: bool):
    """
    Return an AsyncCamoufox context manager that yields a Playwright Browser.
    Usage:
        async with get_browser(headless=False) as browser:
            page = await browser.new_page()
    """
    return AsyncCamoufox(
        headless=headless,
        humanize=True,
    )
