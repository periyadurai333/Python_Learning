'''Abstraction is a process of hiding the implementation details and showing only functionality 
to the user. In Python, abstraction can be achieved by using abstract classes and methods. 
An abstract class can contain one or more abstract methods, which are methods that are declared 
but contain no implementation. Subclasses of the abstract class must provide implementations 
for the abstract methods.'''

from abc import ABC, abstractmethod

class AbstractClassExample(ABC):
    @abstractmethod
    def abstract_method(self):
        pass

class ConcreteClassExample(AbstractClassExample):
    def abstract_method(self):
        return "This is the implementation of the abstract method."

class AnotherConcreteClassExample(AbstractClassExample):
    def abstract_method(self):
        return "This is another implementation of the abstract method."

## real world application examples
    ##