"""Page Object da listagem de produtos."""
from dataclasses import dataclass

from .base_page import BasePage


@dataclass(frozen=True)
class Produto:
    nome: str
    preco: str


class InventoryPage(BasePage):
    ITEM = ".inventory_item"
    NAME = ".inventory_item_name"
    PRICE = ".inventory_item_price"

    def listar_produtos(self) -> list[Produto]:
        items = self.page.locator(self.ITEM).all()
        return [
            Produto(
                nome=i.locator(self.NAME).inner_text(),
                preco=i.locator(self.PRICE).inner_text(),
            )
            for i in items
        ]
