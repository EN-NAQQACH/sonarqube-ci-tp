import pytest

from src.reporting import (
    final_amount,
    loyalty_discount,
    order_summary,
    shipping_cost,
)


def test_shipping_standard_small():
    assert shipping_cost(30) == 10.0


def test_shipping_standard_medium():
    assert shipping_cost(60) == 5.0


def test_shipping_standard_free():
    assert shipping_cost(120) == 0.0


def test_shipping_express():
    assert shipping_cost(30, express=True) == 15.0


def test_shipping_negative():
    with pytest.raises(ValueError):
        shipping_cost(-1)


def test_discount_none():
    assert loyalty_discount(100, 10) == 0.0


def test_discount_5_percent():
    assert loyalty_discount(100, 60) == 5.0


def test_discount_10_percent():
    assert loyalty_discount(100, 120) == 10.0


def test_discount_15_percent():
    assert loyalty_discount(100, 250) == 15.0


def test_discount_negative():
    with pytest.raises(ValueError):
        loyalty_discount(100, -5)
    with pytest.raises(ValueError):
        loyalty_discount(-1, 10)


def test_final_amount_basic():
    assert final_amount(30) == 40.0


def test_final_amount_with_discount_and_free_shipping():
    assert final_amount(120, points=250) == 102.0


def test_final_amount_express():
    assert final_amount(30, express=True) == 45.0


def test_final_amount_zero():
    assert final_amount(0) == 10.0


def test_order_summary():
    assert order_summary(30) == "moyenne: standard, 40.00"
    assert order_summary(10) == "petite: standard, 20.00"
    assert order_summary(10, express=True) == "moyenne: express, 25.00"
    assert order_summary(200, points=250) == "importante: standard, 170.00"
