class Product:
    def __init__(self,name: str,price: float,discount: float=0):
        self.name=name
        self.__price=price
        self.discount=discount
    @property
    def price(self):
        return self.__price

    def get_final_price(self):
        return self.__price * (1-self.discount/100)