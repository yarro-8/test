"""MAGIC МЕТОДЫ"""
"""Их суть в том, чтобы переопределять поведение объекта нашего класса"""

# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __str__(self): #отображает объект для пользователя в строковом формате
#         return f'Студент {self.name},  возраст {self.age}'
    
#     def __repr__(self): #используется больше для разработчика, посмотреть инфу о студенте
#         return f'Student ({self.name}, {self.age})'
    
#     def __eq__(self, other):
#         return self.name == other.name and self.age == other.age
    
# student1 = Student('Андрей', 21)
# student2 = Student('Андрей', 21)
# if student1 == student2:
#     print("Совпадение")

# student = Student("Иван", 22)
# print(student)
# print(repr(student))

# class Vector:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
    
#     def __add__(self, other):
#         if not isinstance(other, Vector): #проверка принадлежности классу
#             raise TypeError('Неверный тип данных')
#         return Vector(self.x + other.x, self.y + other.y)
    
#     def __str__(self):
#         return f'Vector {self.x}, {self.y}'
    
# v1 = Vector(1, 2)
# v2 = Vector(3, 4)
# v3 = v1 + v2
# print(v3)

# class Group:
#     def __init__(self, member):
#         self.member = member

#     def __len__(self):
#         return len(self.member)
    
# group = Group(['Один',  'Два', 'Три'])
# print(len(group))


# import math

# class Vector2D:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def __add__(self, other):
#         return Vector2D(self.x + other.x, self.y + other.y)
    
#     def __sub__(self, other):
#          return Vector2D(self.x - other.x, self.y - other.y)
    
#     def __str__(self):
#         return f'Вектор ({self.x}, {self.y})'
    
#     def length(self):
#         return math.sqrt(self.x**2 + self.y**2)
    
#     def __len__(self):
#         return round(self.length())
    
#     def angle(self):
#         return math.degrees(math.atan2(self.y, self.x))
    
# v1 = Vector2D(1, 6)
# v2 = Vector2D(2, 3)

# print(v1 + v2)
# print(v1 - v2)
# print(len(v1))
# print(len(v2))
# print(f"Длина: {v1.length():}")
# print(f"Длина: {v2.length():}")
# print(f"Угол: {v1.angle():}")
# print(f"Угол: {v2.angle():}")

# class Car:
#     wheels = 4

#     @classmethod
#     def describe(cls):
#         print(f'Все машины имеют {cls.wheels} колеса')

#     @staticmethod
#     def info():
#         print('Машины существуют')

# Car.describe()
# Car.info()

# class BancAccount:
#     interest_rate = 0.01

#     def __init__(self, owner, balance):
#         self.owner = owner
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print(f'{self.owner} пополнил счет на {amount}. Новый баланс: {self.balance}')

#     @classmethod
#     def set_interest_rate(cls, new_rate):
#         cls.interest_rate = new_rate
#         print(f'Процентная ставка изменена на {cls.interest_rate}')

#     @staticmethod
#     def is_valid_amount(amount):
#         return amount > 0
    
# account = BancAccount('Ярослав', 1000)
# account.deposit(100)
# BancAccount.set_interest_rate(0.02)
# print(BancAccount.is_valid_amount(200))

class Library:
    total_books = 0

    def __init__(self, title, status='доступна'):
        self.title = title
        self.status = status
        Library.total_books += 1

    @classmethod
    def get_total_books(cls):
        return f'Всего книг в библиотеке: {cls.total_books}'

    @staticmethod
    def is_book_valid(status):
        if status == 'доступна':
            print('Книга доступна')
        else:
            print('Книга недоступна')

    def change_status(self, new_status):
        self.status = new_status

book1 = Library("Морской волк","доступна")
book2 = Library("Война и мир","доступна")


book1.is_book_valid("доступна")
book2.change_status("аренда")
book2.is_book_valid("")
print(Library.get_total_books())