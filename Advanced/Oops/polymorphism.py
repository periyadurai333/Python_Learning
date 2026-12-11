''' Polymorphism is the ability of an object to take on many forms. In programming, 
it refers to the ability of different classes to be treated as instances of the 
same class through a common interface. This allows for flexibility and reusability in code.'''

'''Types
Function Polymorphism
Class Polymorphism
Operator Polymorphism'''

#-----------------------------------
# Function Polymorphism
'''Function polymorphism allows different functions to have the same name 
    but behave differently based on the arguments passed to them.'''

def print_values(value):
    print('Two values:', value)

def print_values(value1, value2):
    print('Two values:', value1, value2)

'''In-Built Function Polymorphism
    Python has several built-in functions that exhibit polymorphism.'''
print(5)        # Calls __str__ method on integer
print("Hello")  # Calls __str__ method on string

len([1, 2, 3])  # Calls __len__ method on list
len("Hello")  # Calls __len__ method on string
len((1, 2, 3))  # Calls __len__ method on tuple

#-----------------------------------
# Class Polymorphism
'''Class polymorphism allows different classes to have methods with the same name 
    but behave differently based on the class they belong to.'''

class Dog:
    def sound(self):
        return "Woof"

class Cat: 
    def sound(self):
        return "Meow"

#-----------------------------------
# Operator Polymorphism
'''Operator polymorphism in Python allows the same operator to behave 
    differently based on the data type of the operands.'''

print(5 + 3)                # Calls __add__ method on integers
print("Hello" + " World")   # Calls __add__ method on strings
print([1, 2] + [3, 4])      # Calls __add__ method on lists


## Real world example of inheritance
    ## Notification System
    ## Payment Processing