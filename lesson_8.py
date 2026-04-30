# class Book:
#     def __init__(self, title, author, year, id):
#         self.title = title
#         self.author = author
#         self.year = year
#         self.id = id
#         self.is_borrowed = True

#     def borrow(self):
#         if self.is_borrowed:
#             print('Книга есть в наличии')
#             self.is_borrowed = False
#             return True
#         else:
#             print('Книга не найдена')
#             return False
        
#     def return_book(self):
#         if not self.is_borrowed:
#             self.is_borrowed = True
#             print('Книга возвращена')
#         else:
#             print('Книги нет на руках')

#     def show(self):
#         print(self.title, self.author, self.year, self.id, self.is_borrowed)
    

# class Library:
#     def __init__(self):
#         self.books = []

#     def add_book(self, book):
#         if book in self.books:
#             print('Книга уже есть в библиотеке')
#         else:
#             self.books.append(book)
#             print(f'Книга {book.title} добавлена')

#     def show_books(self):
#         for i in self.books:
#             i.show()


# a = Book('Морской волк', 'Джек Лондон', 1904, 232)
# b = Book('Война и мир', 'Лев Толстой', 1894, 334)
# c = Book('1984', 'Джордж Оруэлл', 1956, 118)

# lib = Library()
# lib.add_book(a)
# lib.add_book(b)
# lib.add_book(c)

# lib.show_books()

# class Student:
#     def __init__(self, name):
#         self.name = name
#         self.grades = []

#     def add_grade(self, grade):
#         self.grades.append(grade)

#     def average_grade(self):
#         if self.grades:
#             average = sum(self.grades) / len(self.grades)
#             return average
#         else:
#             return 0

# student1 = Student('Петров')
# student1.add_grade(5)
# student1.add_grade(4)
# student1.average_grade()
# print(student1.grades)
# print(f'{student1.name}: средний балл - {student1.average_grade()}')