'''Method Overriding in Python. Method overriding is fully supported and is a core part of Python's OOP model.
It occurs when a subclass provides a new implementation of a method already defined in its parent class
Requires inheritance.
Supports runtime polymorphism.
Allows subclasses to customize or extend parent behavior without modifying the parent class.
'''

class A:
    def fun1(self):
        print("feature_1 of class A")

class B(A):
    def fun1(self):  # overriding
        print("Modified feature_1 of class A by class B")