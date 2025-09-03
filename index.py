# A simple Book class
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def read(self):
        print(f"You are reading '{self.title}' by {self.author}")


# Child Class (Inheritance)
class EBook(Book):
    def __init__(self, title, author, pages, file_size):
        super().__init__(title, author, pages)  # inherit from Book
        self.file_size = file_size

    def download(self):
        print(f"Downloading '{self.title}' ({self.file_size}MB)")


# Create objects
book1 = Book("Daniel Kosgei", "Chinua Achebe", 350)
ebook1 = EBook("Blossoms of The Savanna", "A Doll's House", 200, 5)

book1.read()
ebook1.read()
ebook1.download()


# Part 2
class Animal:
    def move(self):
        pass  # will be overridden


class Dog(Animal):
    def move(self):
        print("Dog is running")


class Bird(Animal):
    def move(self):
        print("Bird is flying")


class Fish(Animal):
    def move(self):
        print("Fish is swimming")


# Polymorphism in action
animals = [Dog(), Bird(), Fish()]

for a in animals:
    a.move()

