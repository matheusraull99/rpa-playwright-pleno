"""Healing: tenta seletores alternativos quando o primário não acha o elemento."""
import structlog
from playwright.sync_api import Locator, Page, TimeoutError as PWTimeout

log = structlog.get_logger()


def locate_any(page: Page, *selectors: str, timeout_ms: int = 1500) -> Locator:
    """Devolve o PRIMEIRO seletor que conseguir resolver no DOM."""
    last_err: Exception | None = None
    for i, sel in enumerate(selectors):
        try:
            loc = page.locator(sel).first
            loc.wait_for(state="visible", timeout=timeout_ms)
            if i > 0:
                log.warning("healing_used", primary=selectors[0], chosen=sel, position=i)
            return loc
        except PWTimeout as e:
            last_err = e
            continue
    raise PWTimeout(f"Nenhum seletor encontrado em {timeout_ms}ms: {selectors!r}") from last_err
