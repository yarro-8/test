def boil_water():
    print('Налить воду')
    print('Включить чайник')
    print('Ждать кипение')

boil_water()

def hello(name):
    print(f'Привет, {name}')

hello('Ярослав')

def hello_2(name, age):
    print(f'Меня зовут {name}, мне {age} лет')

hello_2('Ярослав', 32)

def add(a, b):
    return a+b
print(add(5,6))

#модуль
import math
print(math.isqrt(16))