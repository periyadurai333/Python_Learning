''' OOPS helps to structure code using classes 
    and objects for better organization and reusability.
    
    Advantages of OOP
Provides a clear structure to programs
Makes code easier to maintain, reuse, and debug
Helps keep your code DRY (Don't Repeat Yourself)
Allows you to build reusable applications with less code
'''

#--------------------------------------
# Class
'''
A class defines what an object should look like. or blueprints for creating objects'''

class Book:
    store = 'F'
    def __init__(self, name, initial_quantity):
        self._name = name
        self.__initial_quantity = initial_quantity
    def get_quantity(self):
        return self.__initial_quantity
    def buy(self, quantity):
        self.__initial_quantity -= quantity
        print(quantity)
    def load_stock(self,quantity):
        self.__initial_quantity += quantity


#--------------------------------------
# Object
'''An object is an instance of a class. It is a specific implementation 
    of the class with its own unique data and behavior.
    
    State: represented by the attributes and reflects the properties of an object.
    Behavior: represented by the methods of an object and reflects the response of an object to other objects.
    Identity: gives a unique name to an object and enables one object to interact with other objects.'''

obj1 = Book('Python',30)
obj2 = Book('Java',100)
obj1.buy(5) 
obj2.buy(10)
obj1.get_quantity()
obj2.get_quantity()


#--------------------------------------
# Dunder Methods or Magic Methods
'''Dunder methods are special methods in Python that have double underscores 
at the beginning and end of their names.
They are used to define the behavior of objects for built-in operations, such as addition, subtraction'''

'''__init__() runs automatically when an object is created, and 
__str__() runs automatically when the object is printed.'''
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        return f"Person: {self.name}"

p1 = Person('Durai',30)
print(p1)

'''
Method	        Called By	    Description
__init__()	    Person(...)	    Runs when a new object is created
__str__()	    print(obj), 	Controls the readable text shown for an object
                str(obj)
__repr__()	    repr(obj)	    Controls the developer-facing representation
__eq__()	    obj1 == obj2	Controls what "equal" means for the class
__add__()	    obj1 + obj2	    Controls what the + operator does
__len__()	    len(obj)	    Returns the "length" of an object
__lt__()	    obj1 < obj2	    Controls how objects are ordered when compared or sorted
__contains__()  item in obj	    Controls what the in operator checks
__call__()	    obj(...)	    Lets an object be called like a function
'''

