#Problem: Create a Book class for a library management system.

#Requirements:

#Fields: title, author, isbn, isAvailable
#Constructor that initializes all fields (book starts as available)
#borrowBook(): marks book as unavailable if currently available, returns success/failure
#returnBook(): marks book as available
#displayInfo(): prints book details including availability status
#solution
class Book:
    def __init__(self, title:str , author:str, isbn:str):
        self.title = title
        self.author = author 
        self.isbn = isbn
        self.is_availible = True
        
    def borrowBook(self):
        if self.is_availible:
            self.is_availible = False
            return "success"
        else:
            return "failure"
    
    
    def return_book(self):
        self.is_availible = True
        
    def display_info(self):
        print(f"{self.title} availibility : {self.is_availible}")        
    
book1 = Book("once", "anurag", "prot")
book1.borrowBook()
book1.display_info()