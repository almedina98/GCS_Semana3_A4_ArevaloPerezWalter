"""cart_service.py — Lógica del carrito de compras (E-commerce).

Cubre RF-03 (agregar/quitar productos) y aporta a RNF-01 (rendimiento)
mediante una caché simple de resultados de catálogo.
"""

from dataclasses import dataclass, field


@dataclass
class CartItem:
    product_id: str
    name: str
    unit_price: float
    quantity: int = 1


@dataclass
class Cart:
    items: dict = field(default_factory=dict)

    def add_item(self, item: CartItem) -> None:
        if item.product_id in self.items:
            self.items[item.product_id].quantity += item.quantity
        else:
            self.items[item.product_id] = item

    def remove_item(self, product_id: str) -> None:
        self.items.pop(product_id, None)

    def total(self) -> float:
        return sum(i.unit_price * i.quantity for i in self.items.values())


class CatalogCache:
    """Caché simple para soportar RNF-01 (búsquedas <= 2s en el 95% de casos)."""

    def __init__(self, ttl_seconds: int = 60):
        self.ttl_seconds = ttl_seconds
        self._store: dict = {}

    def get(self, query: str):
        return self._store.get(query)

    def set(self, query: str, results: list) -> None:
        self._store[query] = results
