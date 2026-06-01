"""Demo end-to-end: abre SauceDemo, faz login, lista produtos."""
import structlog

from ..core.browser import make_browser, new_context
from ..core.config import settings
from ..core.observe import run_observed
from ..pages.login_page import LoginPage

log = structlog.get_logger()


def main() -> None:
    with make_browser() as browser:
        ctx = new_context(browser)
        page = ctx.new_page()
        try:
            with run_observed("sauce_demo", ctx, page):
                inventory = LoginPage(page)
                inventory.open()
                inv = inventory.login(settings.rpa_user, settings.rpa_pass)
                produtos = inv.listar_produtos()
                log.info("produtos_listados", qtd=len(produtos), primeiro=produtos[0].nome)
        finally:
            ctx.close()


if __name__ == "__main__":
    main()
