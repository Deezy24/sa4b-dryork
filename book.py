#!/usr/bin/env python3


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        
    def display(self):
        print(f"Title: {self.title}, Author: {self.author}")
        
    
    def __str__(self):
        return f"'{self.title}' by {self.author}"
    

if __name__ == "__main__":
    book1 = Book("The Cat in the Hat", "Dr. Seuss")
    
    book1.display()
    
    print(book1)
    