"""Wrapper que captura screenshot + trace + HTML em caso de falha."""
import json
import traceback
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

import structlog
from playwright.sync_api import BrowserContext, Page

from .config import settings

log = structlog.get_logger()


@contextmanager
def run_observed(bot_name: str, ctx: BrowserContext, page: Page):
    run_dir = Path(settings.runs_dir) / f"{datetime.utcnow():%Y-%m-%dT%H-%M-%S}_{bot_name}"
    run_dir.mkdir(parents=True, exist_ok=True)
    ctx.tracing.start(screenshots=True, snapshots=True, sources=True)
    try:
        yield run_dir
        ctx.tracing.stop()
        log.info("bot_ok", bot=bot_name, run_dir=str(run_dir))
    except Exception as exc:
        try:
            page.screenshot(path=str(run_dir / "screenshot.png"), full_page=True)
            (run_dir / "page_source.html").write_text(page.content(), encoding="utf-8")
            ctx.tracing.stop(path=str(run_dir / "trace.zip"))
            (run_dir / "error.json").write_text(json.dumps({
                "error": str(exc),
                "type": type(exc).__name__,
                "trace": traceback.format_exc(),
                "url": page.url,
            }, ensure_ascii=False, indent=2), encoding="utf-8")
        except Exception:
            pass
        log.error("bot_fail", bot=bot_name, error=str(exc), run_dir=str(run_dir))
        raise
