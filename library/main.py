#тест pull request
library = []
def add_book():
    try:
        book_id = int(input("Введите индекс книги "))
        title = input("Введите название книги ")
        author = input("Введите автора книги ")
    except ValueError:
        return
    book = {"id": book_id, "title": title, "author": author}
    library.append(book)
    print("Книга добавлена")
    
def get_all():
    for book in library:
        print(f"{book['id']}: {book['title']} {book['author']}")
        
def delete_book():
    title_del = input("Введите книгу, которую нужно удалить ")
    for book in library:
        if book['title']== title_del:
            library.remove(book)
    print("Книга удалена")

def get_book():
    book_id = int(input("Введите id книги "))
    for book in library:
        if book["id"] == book_id:
            print("Найдена книга:", book)
            return
    print("Книга не найдена.")

while True:
        print("\nМеню:")
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Найти книгу по id")
        print("4. Удалить книгу по названию")
        print("5. Выйти")

        choice = input("Выберите действие: ")

        if choice == "1":
            add_book()
        elif choice == "2":
            get_all()
        elif choice == "3":
            get_book()
        elif choice == "4":
            delete_book()
        elif choice == "5":
            print("Выход из программы...")
            break