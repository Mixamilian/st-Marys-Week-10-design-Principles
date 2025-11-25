#SOLID Principles

#Single Responsibility Principle (SPR)
class User:
    def __init__(self, name, email):
        self.__name = name
        self.__email = email

    def send_email(self, message):
        # Code to send email
        pass

#Open/CLosed Principle(OCP)
class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.__width = width
        self.__height = height

    def area(self):
        return self.__width * self.__height

    def perimeter(self):
        return (self.__width*2) +(self.__height*2)

class Circle(Shape):
    def __init__(self, radius):
        self.__radius = radius

    def area(self):
        return 3.14 * self.__radius * self.__radius

    def circumferance(self):
        return 2*3.14 * self.__radius

#Liskov Substitution Principle(ISP)
class Bird:
    def fly(self):
        pass

class LandBird:
    def Cantfly(self):
        pass

class Duck(Bird):
    def fly(self):
        print("Duck flying")

class Ostrich(LandBird):
    def fly(self):
        print("Ostriches cant fly")

#Interface Segregation Principle(ISP)
class MachinePrint:
    def print(self):
        pass

class MachineScan:
    def scan(self):
        pass

class Printer(MachinePrint, MachineScan):
    def print(self):
        print("Printing...")

class Scanner(MachinePrint, MachineScan):
    def scan(self):
        print("Scanning...")

#Dependency Inversion Principle (DIP)
class PaymentGateway:
    def process_payment(self, amount):
        pass

class PaymentProcessor:
    def __init__(self, payment_gateway):
        self.__payment_gateway = payment_gateway

    def make_payment(self, amount):
        self.__payment_gateway.process_payment(amount)

class PayPal(PaymentGateway):
    def process_payment(self, amount):
        print(f"Processing payment of {amount} via PayPal")

class Stripe(PaymentGateway):
    def process_payment(self, amount):
        print(f"Processing payment of {amount} via Stripe")

#Practise
class Library:
    def __init__(self):
        self.__books = []
        self.__patrons = []
        self.__transactions = []

class AddBook(Library):
    def add_book(self, book):
        self.__books.append(book)

class RemoveBook(Library):
    def remove_book(self, book):
        self.__books.remove(book)

class AddPatron(Library):
    def add_patron(self, patron):
        self.__patrons.append(patron)

class RemovePatron(Library):
    def remove_patron(self, patron):
        self.__patrons.remove(patron)

class LendBook(Library):
    def lend_book(self, book, patron):
        if book in self.__books and patron in self.__patrons:
            self.__transactions.append((book, patron))
            self.__books.remove(book)
            return True
        else:
            return False

class ReturnBook(Library):
    def return_book(self, book):
        for transaction in self.__transactions:
            if transaction[0] == book:
                self.__books.append(book)
                self.__transactions.remove(transaction)
                return True
        return False
