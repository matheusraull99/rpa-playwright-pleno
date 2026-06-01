"""Teste de regressão: login + listagem retorna 6 produtos."""
import pytest
from playwright.sync_api import sync_playwright

from src.pages.login_page import LoginPage


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(locale="pt-BR")
        yield ctx.new_page()
        browser.close()


def test_saucedemo_login_lista_6_produtos(page):
    inv = LoginPage(page)
    inv.open()
    inventory = inv.login("standard_user", "secret_sauce")
    produtos = inventory.listar_produtos()
    assert len(produtos) == 6
    assert all(p.preco.startswith("$") for p in produtos)
