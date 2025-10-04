class ECommerceCart:
    def __init__(self, cart_items=None):
        if cart_items is None:
            self.cart_items = {}
        else:
            self.cart_items = cart_items

    def calculate_total_price(self):
        if not self.cart_items:
            return "Cart is empty"

        total_price = sum(self.cart_items.values())

        if len(self.cart_items) > 5:
            total_price *= 0.9

        return f"Total Price: {int(total_price)}"

def input_cart_items():
    cart_items = {}
    print("Enter items and their prices (type 'done' to finish):")

    while True:
        item = input("Item name: ")
        if item.lower() == 'done':
            break
        try:
            price = float(input("Price: "))
        except ValueError:
            print("Please enter a valid price.")
            continue
        cart_items[item] = price

    return cart_items


cart_items = input_cart_items()
cart = ECommerceCart(cart_items)
result = cart.calculate_total_price()
print(result)
