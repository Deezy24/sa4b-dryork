#!/usr/bin/env python3


class Book:
    def __init__(self, title, author, rating):
        self.title = title
        self.author = author
        if not (1 <= rating <= 5):
            raise ValueError("Number must be between 1 and 5")
        self.rating = rating
        
    def display(self):
        print(f"Title: {self.title}, Author: {self.author}, Rating: {self.rating}/5")
        
        
        
    
    def __str__(self):
        return f"'{self.title}' by {self.author} Rating: {self.rating}/5"
    


if __name__ == "__main__":
    book1 = Book(f"The Cat in the Hat", "Dr. Seuss", 5)
    
    book1.display()
    
    print(book1)
    