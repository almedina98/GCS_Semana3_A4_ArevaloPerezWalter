"""test_checkout.py — Pruebas del módulo de checkout.

Valida RF-04 y aporta evidencia para RNF-04 (mantenibilidad, cobertura).
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from checkout_service import Order, PaymentError, process_payment


def test_process_payment_success():
    order = Order(order_id="ORD-001", total=59.90)
    result = process_payment(order, payment_token="tok_abc123")
    assert result.status == "paid"


def test_process_payment_invalid_token():
    order = Order(order_id="ORD-002", total=20.00)
    try:
        process_payment(order, payment_token="")
        assert False, "Debió lanzar PaymentError"
    except PaymentError:
        assert True


def test_process_payment_zero_total():
    order = Order(order_id="ORD-003", total=0)
    try:
        process_payment(order, payment_token="tok_abc123")
        assert False, "Debió lanzar PaymentError"
    except PaymentError:
        assert True


if __name__ == "__main__":
    test_process_payment_success()
    test_process_payment_invalid_token()
    test_process_payment_zero_total()
    print("Todas las pruebas de checkout pasaron correctamente.")
