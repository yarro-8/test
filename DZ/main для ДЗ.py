from library import *
library = {}

while True:
    command = input("Введите команду (add, remove, list, exit): ")
    if command == "add":
        title = input("Введите название книги: ")
        author = input("Введите автора книги: ")
        print(add_book(library, title, author))
    elif command == "remove":
        title = input("Введите название книги: ")
        print(remove_book(library, title))
    elif command == "list":
        print("Список книг: ")
        list_books(library)
    elif command == "exit":
        print("Выход из программы")
        break
    else:
        print("Неизвестная команда")