class Book:
    # using dunder init for assigning attributes dynamically
    def __init__(self,title,author,pub_date,):
        self.title=title
        self.author=author
        self.pub_date=pub_date
        
    # using dunder str to return author of the book
    def __str__(self):
        return f'{self.title} by {self.author}'
    
    # __len__ to retun number of pages
    def __len__(self):
        return self.pages
    # creating an instance to be called
book_one=Book("The Great Gatsby", "F. Scott Fitzgerald", 1925)
book_two=Book("To Kill a Mockingbird", "Harper Lee", 1960)
print(f'book one:{book_one}')
print(f'book two:{book_two}')
print(len(book_one))