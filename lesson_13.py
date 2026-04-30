'''ОСНОВЫ ТЕСТИРОВАНИЯ'''
import unittest
import pytest #обязательно скачать перед импортированием
'''def divide(a,b):
    assert b!=0, "деление на ноль"
    return a/b'''


"""ЮНИТ ТЕСТ"""

"""def divide(a,b):
    if b == 0:
        raise ValueError('Деление на ноль!')
    return a/b

class Test(unittest.TestCase):
    def test_divide(self):
        self.assertEqual(divide(10,2), 5.0)
        self.assertRaises(ValueError, divide, 10, 0)

if __name__ == "__main__":
    unittest.main()"""


"""pytest"""

"""add = lambda a,b: a+b
def test_add():
    assert add(2,3) == 5
    assert add(-1,1) == 0"""

""" нужно прописать в терминале python3 -m pytest /Users/yarro/Documents/Python/lesson_13.py """



# def calc_discont(price, level):
#     if level == 'basic':
#         return price * (1 - 0.05)
#     elif level == 'silver':
#         return price * (1 - 0.1)
#     elif level == 'gold':
#         return price * (1 - 0.15)
#     else:
#         raise ValueError('Unknown level')


# def test_calc_discont():
#     assert calc_discont (1000, 'basic') == 950.0
#     assert calc_discont (1000, 'silver') == 900.0
#     assert calc_discont (1000, 'gold') == 850.0


"""СТРУКТУРЫ ДАННЫХ"""
from collections import deque as dq
a = [1, 2, 3]
d = dq(maxlen=3)
d.append(2)
d.append(3)
d.appendleft(5)
print(d)
d.popleft()
d.appendleft(1)
print(d)
d.rotate(1) # сдвинуть список, вправо или влево, если с минусом
print(d)

from collections import Counter # считает сколько раз входит значение в список
data = ['apple', 'banana', 'apple', 'orange', 'banana', 'banana']
counter = Counter(data)
counter.update(['apple', 'banana', 'grape'])
print(counter)

from collections import defaultdict #словарь, для которого можно задать значение ключа по умолчанию
dd = defaultdict(list)
dd1 = defaultdict(int)

dd['a'].append(1)
dd['a'].append(2)
dd['b'].append(4)
print(dd)