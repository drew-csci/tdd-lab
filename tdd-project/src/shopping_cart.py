"""
Shopping Cart - YOUR TDD IMPLEMENTATION

Instructions:
1. Open tests/test_shopping_cart.py
2. Read Exercise 1
3. Run the test (it will fail - RED)
4. Come back here and write code to make it pass (GREEN)
5. Refactor if needed
6. Move to the next exercise

Remember: Only write enough code to pass the current failing test!
"""

from src.product import Product


class ShoppingCart:
    """
    A shopping cart that holds products and calculates totals.

    You will implement this class using TDD.
    Start with the tests in tests/test_shopping_cart.py
    """

    def __init__(self):
        self.items = {}

    def is_empty(self):
        return len(self.items) == 0

    def item_count(self):
        return sum(self.items.values())

    def total(self):
        return 0
    
    def add(self, product, quantity = 1):
        if product in self.items:
            self.items[product] += quantity
        else:
            self.items[product] = quantity

    def contains(self, product):
        return product in self.items

    def total(self):
        total = 0
        for product, quantity in self.items.items():
            total += product.price * quantity
        return round(total, 2)

    def get_quantity(self, product):
        return self.items.get(product, 0)

    def remove(self, product, quantity = 1):
        if product not in self.items:
            raise ValueError("Product not in cart")
        self.items[product] -= quantity
        if self.items[product] <= 0:
            del self.items[product]

    def clear(self):
        self.items.clear()
