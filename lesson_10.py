# def f(n):
#     i = 1
#     while i <= n:
#         yield i
#         i += 1

# for num in f(10):
#     print(num)

"""ЛОКАЛЬНЫЕ И БЫСТРЫЕ ФУНКЦИИ"""
# через def
# def summa (a, b):
#     return a+b

# лямбда
# summ = lambda a, b: a + b

# print(summ(5, 10))

# ФУНКЦИЯ map - применяет переданную функцию к каждому элементу итерируемого объекта (например, списка)
arr = [1, 2, 3]
print(list(map(lambda x: x**2, arr)))

# ФУНКЦИЯ filter - создает новый список, отвечающий условию

list1 = [i for i in range(10)] #генератор списка
print(list1)
print(list(filter(lambda x: x%2==0, list1)))

# ФУНКЦИЯ reduce - берет два значения
from functools import reduce
new_arr = [i for i in range(1, 6)]
print(reduce(lambda a,b: a*b, new_arr))

# ФУНКЦИЯ zip - нужна для сжатия, объединения
a = [1,2,3]
b = ['a','b','c']
c = list(zip(a,b))
print(c[1][0])

#создаем корзину товаров магазина и высчитать общую сумму товаров в корзине
cart = [(100, 1),(1549, 2), (56, 3)]

def calc_total(cart):
    items_total = map(lambda x: x[0]*x[1], cart) #здесь через индексы перемножаем количество на стоимость
    return reduce(lambda a,b: a+b, items_total)

print(calc_total(cart))

"""ХРАНЕНИЕ ДАННЫХ"""
import csv

with open ('/Users/yarro/Documents/Python/text.csv', 'r', encoding='utf-8') as file:
    text = csv.reader(file)
    for row in text:
        print(row)

#создаем файл csv
data = [
    ['Name', 'Salary', 'Gender'],
    ['Bob', 2000, 'Male'],
    ['Gleb', 200, 'Male'],
    ['Alice', 5000, 'Female']
]
with open('/Users/yarro/Documents/Python/people.csv', 'w', encoding='utf-8', newline='\n') as f:
    text = csv.writer(f)
    text.writerows(data)

