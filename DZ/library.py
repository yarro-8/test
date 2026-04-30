def add_book(library, title, author):
    if title in library:
        return "Книга есть в библиотеке"
    library[title] = author
    return f"Книга '{title}' добавлена"

def remove_book(library, title):
    if title in library:
        del library[title]
        return "Книга удалена"
    return "Книга не найдена"

def list_books(library):
    if not library:
        print("Библиотека пустая")
    for title, author in library.items():
        print(title, author)