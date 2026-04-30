from abc import ABC, abstractclassmethod
from math import sin, radians

class Shape(ABC):
    @abstractclassmethod
    def area(self):
        pass
    @abstractclassmethod
    def get_info(self):
        pass

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        self.area = 3.14 * self.r ** 2
        return self.area
    def get_info(self):
        return f'Радиус круга - {self.r}. Площадь круга - {self.area}'
    
class Rectangle(Shape):
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def area(self):
        self.area = self.a * self.b
        return self.area
    def get_info(self):
        return f'Стороны прямоугольника - {self.a}, {self.b}. Площадь прямоугольника - {self.area}'
    

class Triangle(Shape):
    def __init__(self, a, b, angle):
        self.a = a
        self.b = b
        self.angle = radians(angle)
    def area(self):
        self.area = 0.5 * self.a * self.b * sin(self.angle)
        return self.area
    def get_info(self):
        return f'Стороны треугольника - {self.a}, {self.b}, площадь треугольника - {round(self.area, 2)}'
    

shape1 = Circle(4)
print(shape1.area())
print(shape1.get_info())

shape2 = Rectangle(2,5)
print(shape2.area())
print(shape2.get_info())

shape3 = Triangle(3,6,60)
print(shape3.area())
print(shape3.get_info())