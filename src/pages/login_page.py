"""LoginPage do SauceDemo — usa healing com fallback."""
from ..core.healing import locate_any
from .base_page import BasePage
from .inventory_page import InventoryPage


class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"

    def login(self, user: str, password: str) -> InventoryPage:
        # 2 seletores em ordem de preferência — se o id mudar, healing tenta o data-test
        locate_any(self.page, "#user-name", "[data-test='username']").fill(user)
        locate_any(self.page, "#password", "[data-test='password']").fill(password)
        locate_any(self.page, "#login-button", "[data-test='login-button']").click()
        self.page.wait_for_url("**/inventory.html", timeout=10_000)
        return InventoryPage(self.page)
