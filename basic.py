class Cart:
    def __init__(self):
        self.items = []
    def add_item(self, item):
        self.items.append(item)
    def __len__(self):
        return len(self.items)
    def __str__(self):
        return f"Cart with {len(self.items)}"
    def __add__(self,other):
        new_cart = Cart()
        new_cart.items = self.items + other.items
        return new_cart
cart1 = Cart()
cart1.add_item("Apple")
cart1.add_item("Banana")
cart2 = Cart()
cart2.add_item("Orange")
cart2.add_item("Grapes")
print("Cart 1:", cart1)
print("Cart 1 Items:", cart1.items)
print("Cart 2:", cart2)
print("Cart 2 Items:", cart2.items)
cart3 = cart1 + cart2
print("Combining cart 1 and cart 2:", cart3)
print("Cart 3 Items:", cart3.items)
print("Length of Cart 1:", len(cart1))
print("Length of Cart 2:", len(cart2))
print("Length of Cart 3:", len(cart3))