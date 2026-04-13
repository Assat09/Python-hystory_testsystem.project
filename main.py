from products.base import Product
from products.fragile import FragileProduct
from cart import Cart

tv = Product("Samsung TV", 650000, discount=10)
sofa = Product ("Sofa", 300000)
iron = Product("Iron", 25000, discount=20)
camera =FragileProduct("Instax Mini", 60000, 5000)

cart = Cart()

cart.add_product(tv, 1)
cart.add_product(sofa, 1)
cart.add_product(iron, 2)
cart.add_product(camera, 1)

cart.receipt()
