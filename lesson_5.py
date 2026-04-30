# !!! ИТЕРАТОРЫ !!!
# numbers = [1,2,3]
# iterator = iter(numbers)

# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# # эквивалентно циклу for (цикл сам превращает список в 
# # итератор и с помощью next проходится по нему)

# with open("students.txt") as file:
#     iterator = iter(file)
#     for _ in range(10):
#         print(next(iterator).strip())

"""Нужно создать список самих заказов (заполнить его)
использовать итератор для последовательного перебора этого списка
и вывести через next каждый заказ по одному. 
Если заказы закончились, то нужно обработать ошибку stop iteration"""

# menu = ['Пицца', 'Роллы', 'Хинкали']
# iterator = iter(menu)
# for _ in range(len(menu)):
#     print(next(iterator),end=(" "))

# while True:
#     try:
#         menu = ['Пицца', 'Роллы', 'Хинкали']
#         iterator = iter(menu)
#         for _ in range(5):
#             print(next(iterator))
#     except StopIteration:
#         break

# !!! ГЕНЕРАТОРЫ !!!

# def my_generator():
#     yield 1
#     yield 2
#     yield 3
# gen = my_generator()
# print(next(gen))
# print(next(gen))
# print(next(gen))

# def count_up_to(limit):
#     count = 1
#     while count <= limit:
#         yield count
#         count += 1

# for number in count_up_to(10):
#     print(number)

# even_list = [x for x in range(10) if x%2 == 0]
# print(even_list)

# not_even_dict = {x: x**2 for x in range(10) if x%2 != 0}
# print(not_even_dict)

# def read_file(filename):
#     with open(filename) as file:
#         for line in file:
#             yield line.strip()
# for line in read_file("/Users/yarro/Documents/Python/example.txt"):
#     print(line)

# limit = int(input('Введите предел: '))
# n = int(input('Введите число: '))

# def my_gen(limit, n):
#     for i in range(1, limit+1):
#         if i % n == 0:
#             yield i

# for num in my_gen(limit, n):
#     print(num)

# start = int(input('Введите наименьшее число: '))
# end = int(input('Введите наибольшее число: '))

# def new_gen(start, end):
#     for i in range(start, end+1):
#         if i % 2 == 0:
#             yield i

# for num in new_gen(start, end):
#     print(num)