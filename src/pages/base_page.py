"""Page Object base."""
from playwright.sync_api import Page


class BasePage:
    URL: str = ""

    def __init__(self, page: Page):
        self.page = page

    def open(self) -> None:
        if not self.URL:
            raise ValueError(f"{type(self).__name__}.URL não definido")
        self.page.goto(self.URL, wait_until="domcontentloaded")
