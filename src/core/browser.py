"""Factory de browser/context com defaults sensatos."""
from contextlib import contextmanager
from playwright.sync_api import sync_playwright

from .config import settings


@contextmanager
def make_browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=settings.headless,
            args=["--disable-blink-features=AutomationControlled"],
        )
        yield browser
        browser.close()


def new_context(browser):
    return browser.new_context(
        viewport={"width": 1366, "height": 768},
        locale="pt-BR",
        timezone_id="America/Sao_Paulo",
        user_agent=(
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
        ),
    )
