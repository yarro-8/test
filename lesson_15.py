"""ООП (абстракция)"""

from abc import ABC, abstractclassmethod
"""
class Shape(ABC):
    @property
    @abstractclassmethod
    def name(self):
        pass

    @abstractclassmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, r, name):
        self.radius = r
        self._name = name
    def area(self):
        return 3.14 * self.radius ** 2
    @property
    def name(self):
        return self._name
    
class Rectangle(Shape):
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def area(self):
        return self.a * self.b

krug = Circle(5)
print(krug.area())

primougolnik = Rectangle(5, 10)
print(primougolnik.area())
"""

class Restaurant(ABC):
    @abstractclassmethod
    def calc_price_delivery(self):
        pass
    @abstractclassmethod
    def get_info(self):
        pass
    def __init__(self, name, distance, price):
        self._name = name
        self._distance = distance
        self._price = price
        self._delivery_price = self._distance * self._price

class Tanuki(Restaurant):
    def __init__(self, name, distance, price):
        super().__init__(name, distance, price)
    def calc_price_delivery(self):
        return self._delivery_price
    def get_info(self):
        return f'{self._name}: цена - {self._delivery_price} руб., расстояние {self._distance}'
    

a = Tanuki('Первый', 2, 80)
print(a.calc_price_delivery())
print(a.get_info())