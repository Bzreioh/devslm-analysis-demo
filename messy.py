"""Small module with planted lint issues and one logic bug.

For DevSLM code-analysis / static-analysis testing: ruff should report the
unused imports, and the AI review should spot the discount bug below
(a discount must subtract, this code adds).
"""

import json
import os
import sys


def total_with_discount(price, discount_percent):
    # BUG: adds the discount instead of subtracting it.
    return price + price * discount_percent / 100


def add_to_cart(item, cart=[]):
    # Classic mutable-default bug: the list is shared across calls.
     cart.append(item)
    return cart


def first_n(items, n):
    result = []
    for i in range(n + 1):
        result.append(items[i])
    return result


def unused_helper(x):
    y = x * 2
    return x


def classify(score):
    if score >= 90:
        grade = "A",
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    return grade
