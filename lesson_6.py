"""РАБОТА С ФАЙЛАМИ"""

# file = open('example.txt', 'r', encoding='utf-8') #открываем файл, читаем его (r), на русском языке (utf-8)
# file = open('example.txt', 'w', encoding='utf-8') #записываем в файл
# file = open('example.txt', 'a', encoding='utf-8') #добавляем в конец, не перезаписывая, что было ранее в файле
# with open("/Users/yarro/Documents/Python/example.txt","r", encoding="utf-8") as file:
#     content = file.read()
#     print(content)


# with open('/Users/yarro/Documents/Python/example.txt','r', encoding='utf-8') as file:
#     for line in file:
#         print(line.strip().lower())


# with open('/Users/yarro/Documents/Python/example.txt','w', encoding='utf-8') as file:
#     file.write("Привет, мир\n")
#     file.write("12345\n")
# with open('/Users/yarro/Documents/Python/example.txt','r', encoding='utf-8') as file:
#     con = file.read()
#     print(con)

# with open('/Users/yarro/Documents/Python/example.txt','a', encoding='utf-8') as file:
#     file.write("Привет, мир\n")
#     file.write("12345\n")
# with open('/Users/yarro/Documents/Python/example.txt','r', encoding='utf-8') as file:
#     con = file.read()
#     print(con)

# contacts = {"A": "123-456", "B": "456-789"}
# with open("/Users/yarro/Documents/Python/contacts.txt", "w", encoding="utf-8") as file:
#     for name, phone in contacts.items():
#         file.write(f"{name}:{phone}\n")
# try:
#     with open("/Users/yarro/Documents/Python/contacts.txt", "r", encoding="utf-8") as file:
#         for line in file:
#             print(line.strip())
# except FileNotFoundError:
#     print("Файл не найден")



# with open("image.jpg", "rb") as file:
#     data = file.read()
#     print(f"Прочитано {len(data)} байт") #выведет сколько весит файл в байтах


# import os
# if os.path.exists("/Users/yarro/Documents/Python/example.txt"):
#     print("Файл")
# else:
#     print("Файл не найден")


# import os
# file_name = "/Users/yarro/Documents/Python/party.txt"
# if not os.path.exists(file_name):
#     with open(file_name, "w", encoding="utf-8") as file:
#         pass

# def add_man_name(file_name, man_name):
#     with open(file_name, "a", encoding="utf-8") as file:
#         file.write(f"{man_name}\n")

# def show_names(file_name):
#     try:
#         with open(file_name, "r", encoding="utf-8") as file:
#             names = file.readlines()
#             if names:
#                 print("Список имен: ")
#                 for name in names:
#                     print(name.strip())
#             else:
#                 print("Список пуст")
#     except FileNotFoundError:
#         print("Файл не найден")

# while True:
#     command = input("Введите команду (add, show, exit): ")
#     if command == "add":
#         new_name = input("Введите новое имя: ")
#         add_man_name(file_name, new_name)
#     elif command == "show":
#         show_names(file_name)
#     elif command == "exit":
#         print("Программа завершена.")
#         break
#     else:
#         print("Введена некорректная команда!")


"""АЛГОРИТМЫ"""

# def linear_search(lst, target):
#     for index, value in enumerate(lst):
#         if value == target:
#             return f"Элемент найден на позиции {index+1}"
#     return "Элемент не найден"
    
# numbers = [10, 20, 30, 40]
# print(linear_search(numbers, 30))

# def bubble_sort(lst):
#     n = len(lst)
#     for i in range(n - 1):
#         for j in range(n - 1):
#             if lst[j] > lst[j + 1]:
#                 lst[j], lst[j + 1] = lst[j + 1], lst[j]
#     return lst

# numbers = [23, 54, 6, 7, 65, 87, 33]
# print(bubble_sort(numbers))

"""сортировка методом вставки - посмотреть что это такое"""

