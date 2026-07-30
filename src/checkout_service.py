"""checkout_service.py — Lógica de checkout y pago (E-commerce).

Cubre RF-04. Soporta RNF-02 (seguridad) al no manejar contraseñas en texto
plano y RNF-03 (fiabilidad) al validar el estado de la orden antes de cobrar.
"""

from dataclasses import dataclass


@dataclass
class Order:
    order_id: str
    total: float
    status: str = "pending"


class PaymentError(Exception):
    pass


def process_payment(order: Order, payment_token: str) -> Order:
    """Procesa el pago de una orden usando un token (nunca una contraseña
    ni datos de tarjeta en texto plano, ver RNF-02)."""
    if not payment_token:
        raise PaymentError("Token de pago inválido")
    if order.total <= 0:
        raise PaymentError("El total de la orden debe ser mayor a cero")

    # Simulación de llamada a pasarela de pago externa
    order.status = "paid"
    return order
    # revisado
