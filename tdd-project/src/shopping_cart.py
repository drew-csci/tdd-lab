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
        self.discount = 0
        self.bulk_discount = {}    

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
            price = product.price
            if product in self.bulk_discount:
                buy_qty, free_qty = self.bulk_discount[product]
                cycle = buy_qty + free_qty
                full_cycles = quantity // cycle
                remainder = quantity % cycle
                paid_items = full_cycles * buy_qty + min(remainder, buy_qty)
                total += paid_items * price
            else:
                total += quantity * price
        discounted_total = total * (1 - self.discount / 100)
        return round(discounted_total, 2)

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

    def apply_discount(self, percent):
        if percent < 0 or percent > 100:
            raise ValueError("Invalid discount")
        self.discount = percent

    def remove_discount(self):
        self.discount = 0

    def set_bulk_discount(self, product, buy_quantity, free_quantity):
        self.bulk_discount[product] = (buy_quantity, free_quantity)
