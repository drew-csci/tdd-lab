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
        """Initialize an empty shopping cart."""
        self.items = {}

    def is_empty(self):
        """Return True if the cart has no items."""
        return len(self.items) == 0

    def item_count(self):
        """Return the total number of items in the cart."""
        return len(self.items)

    def total(self):
        """Return the total price of all items in the cart."""
        return 0
    
    def add(self, product):
        self.items[product] = 1

    def contains(self, product):
        return product in self.items

    def total(self):
        total = 0
        for product, quantity in self.items.items():
            total += product.price * quantity
        return round(total, 2) 
