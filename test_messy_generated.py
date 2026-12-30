import pytest
from messy import total_with_discount
from messy import add_to_cart

def test_total_with_discount_happy_path():
    assert total_with_discount(100, 10) == 110
    assert total_with_discount(200, 20) == 240
    assert total_with_discount(50, 5) == 52.5


import pytest
from messy import total_with_discount
from messy import add_to_cart

def test_total_with_discount_edge_case_zero_discount():
    assert total_with_discount(100, 0) == 100


import pytest
from messy import total_with_discount
from messy import add_to_cart

def test_total_with_discount_edge_case_negative_discount():
    with pytest.raises(ValueError):
        total_with_discount(100, -10)


import pytest
from messy import total_with_discount
from messy import add_to_cart

def test_add_to_cart_happy_path():
    cart = add_to_cart("apple")
    assert cart == ["apple"]
    cart = add_to_cart("banana")
    assert cart == ["apple", "banana"]
