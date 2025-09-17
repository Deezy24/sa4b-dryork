#!/usr/bin/env python3


class Book:
    def __init__(self, title, author, rating, status):
        self.title = title
        self.author = author

        # validate rating between 1–5
        if not (1 <= rating <= 5):
            raise ValueError("Rating must be between 1 and 5")
        self.rating = rating

        # validate status
        valid_status = ["Available", "Checked Out", "Reserved"]
        if status not in valid_status:
            raise ValueError(f"Status must be one of {valid_status}")
        self.status = status
        
    def display(self):
        print(
            f"Title: {self.title}, Author: {self.author}, "
            f"Rating: {self.rating}/5, Status: {self.status}"
        )
    
    def __str__(self):
        return (
            f"'{self.title}' by {self.author}, "
            f"Rating: {self.rating}/5, Status: {self.status}"
        )


if __name__ == "__main__":
    # Example usage
    book1 = Book("The Cat in the Hat", "Dr. Seuss", 5, "Available")
    book1.display()
    print(book1)

    