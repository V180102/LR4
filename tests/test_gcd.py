import pytest
from src.gcd import gcd

def test_gcd_zero_input():
    # Оба нуля — вернуть 0 по договорённости
    assert gcd(0, 0) == 0
    assert gcd(0, 5) == 5
    assert gcd(7, 0) == 7

def test_gcd_coprime():
    assert gcd(13, 17) == 1
    assert gcd(35, 64) == 1

def test_gcd_same_numbers():
    assert gcd(5, 5) == 5
    assert gcd(-7, -7) == 7  # знак игнорируем

def test_gcd_negative_inputs():
    assert gcd(-24, 18) == 6
    assert gcd(24, -18) == 6

def test_gcd_type_error():
    with pytest.raises(TypeError):
        gcd(5.5, 3)
    with pytest.raises(TypeError):
        gcd("12", 10)