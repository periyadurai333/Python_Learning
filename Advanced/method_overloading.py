'''Method overloading is a feature in object-oriented programming that allows a class to have multiple methods 
with the same name but different parameters. This allows for more flexibility and code reusability, 
as the same method name can be used to perform different tasks based on the input parameters.
But in python, method overloading is not natively supported like in other languages such as Java or C++.
'''

## We can achieve method overloading in Python using default arguments, 
# variable-length arguments, or by using decorators.

## Using default arguments
class example:
   def add(self, a=None, b=None, c=None):
      return a+b+c
   

## Using dispatch decorators
from multipledispatch import dispatch
class example:
   @dispatch(int, int)
   def add(self, a, b):
      x = a+b
      return x
   @dispatch(int, int, int)
   def add(self, a, b, c):
      x = a+b+c
      return x

obj = example()

print (obj.add(10,20,30))
print (obj.add(10,20))