"""Tests for converter.py"""

from converter import (
    km_to_miles,
    miles_to_km,
    kg_to_lbs,
    lbs_to_kg,
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
)


def test_km_to_miles():
    assert round(km_to_miles(1), 4) == 0.6214


def test_miles_to_km():
    assert round(miles_to_km(1), 4) == 1.6093


def test_kg_to_lbs():
    assert round(kg_to_lbs(1), 4) == 2.2046


def test_lbs_to_kg():
    assert round(lbs_to_kg(1), 4) == 0.4536


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32.0
    assert celsius_to_fahrenheit(100) == 212.0


def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0.0
    assert fahrenheit_to_celsius(212) == 100.0
