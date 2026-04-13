from.base import Product

class FragileProduct(Product):
    def __init__(self, name, price, packing_cost):
        super().__init__(name, price)
        self.packing_cost=packing_cost

    def get_final_price(self):
        return self.price + self.packing_cost