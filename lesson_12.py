""""ВИРТУАЛЬНОЕ ОКРУЖЕНИЕ"""
# для создания окружения нужно прописать в терминале python3 -m venv venv
# для активации окружения нужно прописать source /Users/yarro/Documents/Python/venv/bin/activate
# скачать через pip install pygame
# скачать библиотеки с их версиями pip freeze > requirement.txt
# чтобы скачать все, что записано в файле pip install -r requirement.txt
# deactivate чтобы отключить среду

"""JSON"""

# import json

# data = {'Name': 'Yaroslav',
#         'Age': 31,
#         'Skills': ['python', 'english']}

# with open('/Users/yarro/Documents/Python/exp.json', mode='w', encoding='utf-8') as file:
#     json.dump(obj=data, fp=file, indent=4)

"""РЕКУРСИЯ"""
# def factorial(n):
#     if n==1:
#         return 1
#     return n*factorial(n-1)

# print(factorial(8))


# def fibanachi(n):
#     if n <= 1:
#         return 1
#     return fibanachi(n-2) + fibanachi(n-1)

# for i in range(10):
#     print(fibanachi(i), end=" ")

"""написать рекурсию которая считает сумму чисел от 0 до n"""

# def calc_sum(n):
#     if n == 0:
#         return 0
#     return n+calc_sum(n-1)

# print(calc_sum(6))

def step(n, s):
    if s == 0:
        return 1
    elif s == 1:
        return n**s
    elif s%2 == 0:
        return step(n, s//2) * step(n, s//2)
    elif s%2!=0:
        return step(n, s-1)*n

print(step(2,10))
