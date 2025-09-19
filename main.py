from library import Book, Library

def seed_data(lib):
    lib.add_book(Book("Clean Code", "Robert C. Martin", 2008))
    lib.add_book(Book("Deep Learning", "Ian Goodfellow", 2016))
    lib.add_book(Book("Python Crash Course", "Eric Matthes", 2019))


def main():
    lib = Library()
    seed_data(lib)
        
    while True:
        print("\n===== MENU =====")
        print("1. Xem tất cả sách")
        print("2. Tìm sách theo tác giả")
        print("3. Mượn sách")
        print("4. Trả sách")
        print("5. Thoát")
        choice = input("Chọn chức năng: ")

        if choice == "1":
            lib.show_books()

        elif choice == "2":
            author = input("Nhập tên tác giả: ")
            found = lib.find_by_author(author)
            if found:
                print("\nKết quả tìm kiếm:")
                for book in found:
                    print(book)
            else:
                print("Không tìm thấy sách của tác giả này.")

        elif choice == "3":
            lib.show_books()
            idx = int(input("Nhập số thứ tự sách muốn mượn: ")) - 1
            lib.borrow_book(idx)

        elif choice == "4":
            lib.show_books()
            idx = int(input("Nhập số thứ tự sách muốn trả: ")) - 1
            lib.return_book(idx)

        elif choice == "5":
            print("📚 Tạm biệt!")
            break
        else:
            print("⚠️ Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()