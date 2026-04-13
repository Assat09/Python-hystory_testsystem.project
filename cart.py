from products.base import Product


class Cart:
    def __init__(self):
        self.items=[]

    def add_product(self, product, quantity=1):
        self.items.append((product, quantity))

    def get_total(self):
        total = 0
        for product, qty in self.items:
            total += product.get_final_price() * qty
        return total
    def receipt(self):
        print("ЧЕК")
        print("-" * 20)

        for product, qty in self.items:
            print(f"{product.name} x{qty}-{product.get_final_price() * qty:.2f} тг")

        print("-" * 20)
        print(f"Жалпы: {self.get_total():.2f} тг")