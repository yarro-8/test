"""a = ['fdd', 'sdfa', 'rgew', '212', 'fgg', '223']
for i in a:
    if i.isdigit():
        print(int(i))"""
# снова ООП
"""
class Dog:

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.leg_count = 4

    def info(self):
        print(f'Имя собаки: {self.name}')
        print(f'Возраст собаки: {self.age}')

animal1 = Dog('Бобик', 10)
animal2 = Dog('Шарик', 4)
animal1.info()
animal2.info()
print(animal1.leg_count)
animal2.leg_count = 3
print(animal2.leg_count)
"""

"""
class Rectangle:

    def __init__(self, a, b):
        self.a = a
        self.b = b

    def area(self):
        return self.a * self.b
    
    def perimeter(self):
        return 2*(self.a + self.b)
    
rect1 = Rectangle(5, 10)
print(f'Площадь = {rect1.area()}, периметр = {rect1.perimeter()}')
"""

class Product:
    def __init__(self, name: str=None, price: int=0):
        self.name = name
        self.price = price

    def get_info(self):
        print(f'Наименовение - {self.name}, цена - {self.price}')

    def change_price(self, amount):
        self.price += amount

#наследование
class Food(Product):
    def __init__(self, name: str=None, price: int=0, exp_date: str=None):
        super().__init__(name, price)
        self.exp_date = exp_date
    def get_info(self):
        print(f'Наименовение - {self.name}, цена - {self.price}, срок годности - {self.exp_date}')

class Clothes(Product):
    def __init__(self, name: str=None, price: int=0, size: str=None):
        super().__init__(name, price)
        self.size = size

    def get_info(self):
        print(f'Наименовение - {self.name}, цена - {self.price}, размер - {self.size}')

class Drinks(Food):
    def __init__(self, name = None, price = 0, exp_date = None, volume: float=0.0):
        super().__init__(name, price, exp_date)
        self.volume = volume
    def get_info(self):
        print(f'Наименовение - {self.name}, цена - {self.price}, срок годности - {self.exp_date}, объем - {self.volume}')

class Cart:
    def __init__(self):
        self.List_products = []

    def add_item(self, item):
        self.List_products.append(item)

    def show_items(self):
        print('===========Товары============')
        for item in self.List_products:
            item.get_info()

    def total_price(self):
        total = 0
        for item in self.List_products:
            total += item.price
        return total


bread = Food('хлеб', 200, '03.04.2026')
jacket = Clothes('Куртка', 5000, 'XL')
moloko = Drinks('Молоко', 120, '04.04.2026', 0.5)

bread.get_info()
jacket.get_info()
moloko.get_info()

jacket.change_price(2000)
jacket.get_info()

cart1 = Cart()
cart1.add_item(bread)
cart1.add_item(moloko)
cart1.show_items()
print(f'Сумма покупок {cart1.total_price()}')