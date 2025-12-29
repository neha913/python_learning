# Class Examples

# 1. Person Class
class Person:
    """
    A simple class representing a person with name and age attributes.
    """
    def __init__(self, name, age):
        self.name = name
        self.age = age


# 2. BankAccount Class
class BankAccount:
    """
    A class representing a bank account with account number, balance, and customer name.
    Includes methods for depositing, withdrawing, and checking balance.
    """
    def __init__(self, account_number, balance, customer_name):
        self.account_number = account_number
        self.balance = balance
        self.customer_name = customer_name
    
    def deposit(self, amount):
        """
        Deposits money into the account.
        
        Args:
            amount: The amount to deposit
        """
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. New balance: ${self.balance}")
        else:
            print("Deposit amount must be positive")
    
    def withdraw(self, amount):
        """
        Withdraws money from the account.
        
        Args:
            amount: The amount to withdraw
        """
        if amount > 0:
            if amount <= self.balance:
                self.balance -= amount
                print(f"Withdrew ${amount}. New balance: ${self.balance}")
            else:
                print("Insufficient funds")
        else:
            print("Withdrawal amount must be positive")
    
    def check_balance(self):
        """
        Returns and displays the current account balance.
        """
        print(f"Account balance: ${self.balance}")
        return self.balance


# 3. Book Class with Class Method
class Book:
    """
    A class representing a book with title and author.
    Includes a class method to create an instance from a string.
    """
    def __init__(self, title, author):
        self.title = title
        self.author = author
    
    @classmethod
    def from_string(cls, book_string):
        """
        Creates a Book instance from a string in the format "Title, Author".
        
        Args:
            book_string: A string in the format "Title, Author"
        
        Returns:
            A new Book instance
        """
        title, author = book_string.split(", ")
        return cls(title, author)
    
    def __str__(self):
        return f"Title: {self.title}, Author: {self.author}"


# 4. Animal Inheritance Example
class Animal:
    """
    Base class representing an animal with a sound method.
    """
    def sound(self):
        """
        Returns the sound made by the animal.
        """
        return "Some generic animal sound"


class Dog(Animal):
    """
    Subclass of Animal representing a dog.
    """
    def sound(self):
        """
        Overrides the sound method to return a dog's sound.
        """
        return "Woof! Woof!"


class Cat(Animal):
    """
    Subclass of Animal representing a cat.
    """
    def sound(self):
        """
        Overrides the sound method to return a cat's sound.
        """
        return "Meow! Meow!"


# 5. Multiple Inheritance Example
class Flyable:
    """
    A mixin class representing the ability to fly.
    """
    def fly(self):
        return "Flying high in the sky!"


class Swimmable:
    """
    A mixin class representing the ability to swim.
    """
    def swim(self):
        return "Swimming in the water!"


class Duck(Animal, Flyable, Swimmable):
    """
    A class that inherits from Animal, Flyable, and Swimmable.
    Demonstrates multiple inheritance.
    """
    def sound(self):
        """
        Overrides the sound method to return a duck's sound.
        """
        return "Quack! Quack!"


# Example Usage and Testing

if __name__ == "__main__":
    print("=" * 50)
    print("1. Person Class:")
    print("=" * 50)
    person = Person("Alice", 25)
    print(f"Name: {person.name}")
    print(f"Age: {person.age}")
    
    print("\n" + "=" * 50)
    print("2. BankAccount Class:")
    print("=" * 50)
    account = BankAccount("ACC123456", 1000, "John Doe")
    print(f"Account Number: {account.account_number}")
    print(f"Customer Name: {account.customer_name}")
    account.check_balance()
    account.deposit(500)
    account.withdraw(200)
    account.check_balance()
    
    print("\n" + "=" * 50)
    print("3. Book Class with Class Method:")
    print("=" * 50)
    book = Book.from_string("Python Programming, John Doe")
    print(f"Title: {book.title}")
    print(f"Author: {book.author}")
    
    print("\n" + "=" * 50)
    print("4. Animal Inheritance Example:")
    print("=" * 50)
    animal = Animal()
    dog = Dog()
    cat = Cat()
    print(f"Animal sound: {animal.sound()}")
    print(f"Dog sound: {dog.sound()}")
    print(f"Cat sound: {cat.sound()}")
    
    print("\n" + "=" * 50)
    print("5. Multiple Inheritance Example:")
    print("=" * 50)
    duck = Duck()
    print(f"Duck sound: {duck.sound()}")
    print(f"Duck can: {duck.fly()}")
    print(f"Duck can: {duck.swim()}")