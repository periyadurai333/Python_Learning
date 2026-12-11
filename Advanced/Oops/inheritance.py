# Inheritance
'''Inheritance allows a class (child class) to acquire properties and methods of another class (parent class). 
    It supports hierarchical classification and promotes code reuse.'''

''' Risks & Trade-offs
Multiple inheritance can cause MRO conflicts.
Hybrid inheritance may reduce readability.
Deep inheritance chains make debugging harder.
Mixins should be small and focused to avoid accidental method overrides.'''


class Book: # Super class
    def __init__(self, name, pages=None):
        self._name = name
        self.pages = pages
    def number_of_pages(self, pages):
        self.pages = pages
        print('The number of pages in the book is: ', self.pages)

class EBook(Book): # Sub class
    def __init__(self, name, pages, file_size):
        super().__init__(name, pages) # Calling the parent class constructor
        self.file_size = file_size
    def get_file_size(self):
        return self.file_size
    def number_of_pages(self, pages): # Method overriding
        self.pages = pages
        print('The number of pages in the ebook is: ', self.pages)
        super().number_of_pages(pages) # Calling the parent class method


# Types of Inheritance
# 1. Single Inheritance
    '''Single inheritance allows a child class to inherit from a single parent class.'''

class Grandparent:
    def __init__(self, name):
        self.name = name
class Child(Grandparent):
    def __init__(self, name, age):  
        super().__init__(name)
        self.age = age
## Real world example of inheritance
    ## Exception Handling
    ## File Handling
    ## Database Connectivity
    ## Resource Management in Falsk

# 2. Multiple Inheritance
    '''Multiple inheritance allows a child class to inherit from multiple parent classes.'''

class Parent:
    def __init__(self, age):
        self.age = age

class Child(Grandparent, Parent):
    def __init__(self, name, age, grade):
        Grandparent.__init__(self, name)
        Parent.__init__(self, age)
        self.grade = grade

## Real world example of inheritance
    ## multiple inheritance is used in GUI frameworks like PyQt and Tkinter, where a widget class can inherit from multiple parent classes to combine different functionalities.

# 3. Multilevel Inheritance
    '''Multilevel inheritance allows a child class to inherit from a parent class, 
    which in turn inherits from another parent class.'''

class Parent1(Grandparent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

class Child(Parent1):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

## Real world example of inheritance
    ## Validation of data in layers

# 4. Hierarchical Inheritance
    '''Hierarchical inheritance allows multiple child classes to inherit from a single parent class.'''

class Child1(Grandparent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

class Child2(Grandparent):
    def __init__(self, name, grade):
        super().__init__(name)
        self.grade = grade

## real world example of inheritance
    ## ORM - object relational mapping

# 5. Hybrid Inheritance
    '''Hybrid inheritance is a combination of two or more types of inheritance. 
    It allows a child class to inherit from multiple parent classes, 
    which may themselves have their own parent classes.'''

class Parent2(Grandparent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

class Child3(Parent2, Parent):
    def __init__(self, name, age, grade):
        Parent2.__init__(self, name, age)
        Parent.__init__(self, age)
        self.grade = grade

## real world example of inheritance
    ## api 

# 6. Multipath Inheritance
    '''Multipath inheritance occurs when a child class inherits from 
    multiple parent classes that share a common ancestor.'''

class Parent3(Grandparent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

class Child4(Parent2, Parent3):
    def __init__(self, name, age, grade):
        Parent2.__init__(self, name, age)
        Parent3.__init__(self, name, age)
        self.grade = grade

# 7. Cyclic Inheritance
    '''Cyclic inheritance occurs when a class inherits from itself, 
    either directly or indirectly. This can lead to infinite loops and is generally considered bad practice.'''


# 8. Repeated Inheritance
    '''Repeated inheritance occurs when a child class inherits from a parent 
    class multiple times through different paths.'''

class Parent6(Grandparent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

class Child6(Parent6):
    def __init__(self, name, age, grade):
        Parent6.__init__(self, name, age)
        self.grade = grade

class Child7(Parent6):
    def __init__(self, name, age, grade):
        Parent6.__init__(self, name, age)
        self.grade = grade

# 9. Diamond Inheritance
    '''Diamond inheritance occurs when a child class inherits from two or more classes 
    that have a common ancestor.'''
class Parent7(Grandparent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

class Child8(Parent7):
    def __init__(self, name, age, grade):
        Parent7.__init__(self, name, age)
        self.grade = grade  

## Avoiding Diamond Inheritance Problem
    '''To avoid the diamond inheritance problem, 
    Python uses the C3 linearization algorithm to 
    determine the method resolution order (MRO) of classes.
    This algorithm ensures that each class is only 
    called once in the inheritance hierarchy, 
    and that the order of method calls is consistent 
    with the order in which classes are defined.'''