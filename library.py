class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.available = True   # còn sách để mượn không, mặc định True

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"{self.title} - {self.author} ({self.year}) | {status}"
    
    def borrow(self):
        if self.available == True:
            self.available = False
            print(f"Đã mượn: <{self.title}>")
        else:
            print(f"Sách <{self.title}> đã được mượn!")
    
    def return_book(self):
        if not self.available:
            self.available = True
            print(f"Đã trả: <{self.title}>")
        else:
            print(f"Sách <{self.title}> đang sẵn sàng, không cần trả.")
        
class Library:
    def __init__(self):
        self.books = []
    
    #add_book(book): thêm sách mới.
    def add_book(self,book):
        self.books.append(book)
    
    #show_books(): in toàn bộ sách (gọi print(book) từng quyển).
    def show_books(self):
        if not self.books:
            print("\t\t=== THƯ VIỆN TRỐNG ===")
            return
        print("\t\t === DANH SÁCH SÁCH ===")
        for idx,book in enumerate(self.books, 1):
            print(f"{idx}. {book}")
    
    #find_by_author(author): trả về danh sách sách theo tên tác giả.
    def find_by_author(self, author):
        return [book for book in self.books if author.lower() in book.author.lower()]
        
    #find_available(): liệt kê sách còn có thể mượn.
    def find_available(self):
        return [book for book in self.books if book.available]
    
    def borrow_book(self, index):
        if 0 <= index < len(self.books):
            self.books[index].borrow()
        else:
            print("❌ Không tìm thấy sách.")

    def return_book(self, index):
        if 0 <= index < len(self.books):
            self.books[index].return_book()
        else:
            print("❌ Không tìm thấy sách.")