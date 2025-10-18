                ######### Function #####
# functions are groups of related statements that can be called together, that typically perform a specific task, and which may or may not take a set of parameters or return a value

## Types of Function
# Built-in functions examples
print(len("Hello"))          #Output: 5
print(type(123))             #Output: <class 'int'>
print(int("456"))            #Output: 456
print(str(789))              #Output: '789'

# User-defined functions
def greet():                   # Function without parameters
    return "Hello, World!"  # Return statement
def greet(name):               # Function with a parameter
    return f"Hello, {name}!"  # Return statement
def greet(name="Guest"):       # Function with a default parameter
    return f"Hello, {name}!"  # Return statement

# Docstring example
def add(a, b):  # Multiple parameters
    """Returns the sum of a and b."""
    return a + b

# Returning values
def get_coordinates(n):
    return n*n, n+n  # Returns a tuple (25, 10) if n=5

print(add.__doc__)  # Output: Returns the doc string of the function


# Higher-order functions
def apply_function(func, value):
    return func(value) 
print(apply_function(greet, 'Higher-Order'))  # Output: Hello, Higher-Order!

# Function with variable-length arguments or Arbitrary arguments
def sum_all(*args):  # args is a tuple of all arguments
    return sum(args)
print(sum_all(1, 2, 3, 4))  # Output: 10

# Positional and keyword arguments
def display_info(*args, **kwargs):
    for arg in args:
        print(f"Arg: {arg}")
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Anonymous functions with filter, map, reduce
    #an anonymous function is one that does not have a name and can only be used at the point that it is defined

    # Lambda functions (anonymous functions)
square = lambda x: x * x
print(square(5))  # Output: 25

numbers = [1, 2, 3, 4, 5]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))  # Output: [2, 4]
squared_numbers = list(map(lambda x: x**2, numbers))        # Output:   [1, 4, 9, 16, 25]
print(squared_numbers)  # Output: [1, 4, 9, 16, 25] [1, 4, 9, 16, 25]
from functools import reduce    
sum_of_numbers = reduce(lambda x, y: x + y, numbers)  # Output: 15
print(sum_of_numbers)  # Output: 15

print((lambda x: x + 1)(2))
# (lambda *args: sum(args))(1,2,3) # output: 6
# (lambda **kwargs: sum(kwargs.values()))(one=1, two=2, three=3) # output : 6

                ######### Decorators #########
# A decorator is a special type of function that modifies the behavior of another function. 
# Decorators allow you to wrap a function with additional functionality without changing its code directly.
def decorator_function(original_function):
    def wrapper_function(*args, **kwargs):
        print(f"Wrapper executed before {original_function.__name__}")
        return original_function(*args, **kwargs)
    return wrapper_function

@decorator_function
def greet():
    return "Hello, World!"

print(greet())  # Output: Wrapper executed before greet

                ######### Lambda Closures ######### #####
# A closure is a nested function that captures the variables from its enclosing scope.  
def outer_function(msg):
    def inner_function():
        print(msg)
    return inner_function   
hi_func = outer_function("Hello, Closure!")
hi_func()  # Output: Hello, Closure!

# using closures with lambda
def make_multiplier(factor):
    return lambda x: x * factor
double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5))  # Output: 10
print(triple(5))  # Output: 15

numbers = 'one', 'two', 'three'
funcs = []
for n in numbers:
    funcs.append(lambda n=n: print(n))

for f in funcs:
    f()