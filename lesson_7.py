"""ЕЩЕ АЛГОРИТМЫ"""
# Структура данных stack
# stack = []
# stack.append(1)
# stack.append(2)
# stack.append(3)
# stack.append(4)
# stack.pop()
# print(stack)
# top = stack[-1]
# print(top)

# # Структура данных queue (очередь)
# from collections import deque
# queue = deque()
# queue.append(1)
# queue.append(2)
# queue.append(3)
# queue.popleft()
# print(queue)

# Бинарный поиск
# def binary_search(lst, target):
#     left = 0
#     right = len(lst) - 1

#     while left <= right:
#         mid = (left + right) // 2
#         if lst[mid] == target:
#             return f"Элемент найден на позиции {mid}"
#         elif lst[mid] < target:
#             left = mid + 1
#         else:
#             right = mid - 1
#     return "Элемент не найден"

# numbers = [1,2,4,5,7,9,12,45,78,90]
# print(binary_search(numbers, 7))
# print(binary_search(numbers, 345))

# Сортировка методом объединения
# def merge_sort(lst):
#     if len(lst) <= 1:
#         return lst
#     mid = len(lst) // 2
#     left_half = merge_sort(lst[:mid])
#     right_half = merge_sort(lst[mid:])

#     sorted_list = []
#     i = j = 0
#     while i < len(left_half) and j < len(right_half):
#         if left_half[i] < right_half[j]:
#             sorted_list.append(left_half[i])
#             i+=1
#         else:
#             sorted_list.append(right_half[j])
#             j+=1
#     sorted_list.extend(left_half[i:])
#     sorted_list.extend(right_half[j:])

#     return(sorted_list)

# numbers = [38, 27, 43, 3, 9, 82, 10]
# print(merge_sort(numbers))
# print(sorted(numbers))


# from collections import deque
# queue = deque()

# while True:
#     command = input("Введите команду (add, service, show, exit): ").strip().lower()
    
#     if command == 'add':
#         id = int(input("Введите ID клиента: "))
#         if id < 0:
#             print("Введите неотрицательное значение")
#         else:
#             queue.append(id)
#             print(f'Клиент {id} добавлен в очередь')

#     elif command == "service":
#         if queue:
#             first = queue.popleft()
#             print(f"Клиент {first} обслужен")
#         else:
#             print("Очередь пуста")

#     elif command == "show":
#         if queue:
#             print(f"Текущая очередь: {list(queue)}")
#         else:
#             print("Очередь пуста")

#     elif command == "exit":
#         print("Программа завершена")
#         break

#     else:
#         print("Неизвестная команда")

"""ОСНОВЫ ООП"""

class Car:
    wheels = 4
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
    def drive(self):
        print(f"{self.brand} едет")

my_car = Car("Toyota", "красный")
my_car2 = Car("Ford", "синий")

# print(my_car.brand)
# print(my_car2.brand)

my_car.drive()