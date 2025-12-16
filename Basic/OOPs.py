from abc import ABC, abstractmethod
class Book(ABC):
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
    @abstractmethod
    def describe_format(self):
        return "This publication has a generic format."

class Ebook(Book):
    def __init__(self,  name, initial_quantity, file_size):
        self.file_size = file_size
        super().__init__(name, initial_quantity)
    def update_file_size(self, file_size):
        self.file_size = file_size

class IRC(Ebook):
    def __init__(self, name, initial_quantity, file_size, block_number):
        super().__init__(name, initial_quantity, file_size)
        self.block_number = block_number
    def update_block_number(self, block_number):
        self.block_number = block_number
class IRCP:
    def __init__(self,block_number):
        self.block_number = block_number
    def update_block_number(self, block_number):
        self.block_number = block_number
    def __str__(self):
        pass

class PhysicalBook(Book, IRCP):
    def __init__(self, name, initial_quantity, page_numbers, block_number):
        Book.__init__(self,name, initial_quantity)
        IRCP.__init__(self,block_number)
        self.page_numbers = page_numbers
        len(page_numbers)
    # def describe_format(self):
    #     # Specific implementation for PhysicalBook
    #     return "This is a physical copy with paper pages."

phyb = PhysicalBook('Python',30, 100,'1F 1R')
phyb.__initial_quantity = 100
phyb.load_stock(10)
phyb._name = 'Java'
print(phyb.get_quantity())

# python, java = IRC('Python',30, '15mb','1F 1R'), IRC('Java',100, '20mb','1F 2R')
# python.buy(5)
# python.load_stock(15)
# python.update_file_size('20mb')

# java.buy(5)
# java.load_stock(15)
# java.update_file_size('20mb')

# print(python.initial_quantity)



## Decorators
from functools import wraps

def decorator(access):
    def deco(input_func):
        @wraps(input_func)
        def wrapper(*args, **kwargs):
            '''It is a wrapper function'''
            print('Hi')
            if access in args:
                input_func(*args, **kwargs)
        return wrapper
    return deco

@decorator('Book')
def greet(name):
    '''it is a greet function'''
    print('Hello '+name)

greet('Book')



## Files
import csv
data = ['book',20,'sales']

with open("myfile.csv", "w") as file:
    writer = csv.writer(file)
    writer.writerow(data)

with open("myfile.csv", "r") as file:
    reader = csv.reader(file)
    for line in reader:
        print(line)

import csv
# with open("module/myfile1.csv", "r") as file:
#     reader = csv.DictReader(file)
#     for line in reader:
#         print(line)

field_names = ['name', 'age']
data = [{'name':'bala','age': 25},{'name':'balakumar','age': 30},{'name':'balamurugan','age': 35}]
with open("module/myfile1.csv", "a") as file:
    writer = csv.DictWriter(file, fieldnames=field_names)
    writer.writeheader()
    writer.writerows(data)


## Logging
import logging
logging.basicConfig(filename="newfile.log",
                    format='%(asctime)s %(message)s',
                    filemode='w', level='DEBUG')
logger = logging.getLogger()

logger.debug("Harmless debug Message")
logger.info("Just an information")
logger.warning("Its a Warning")
logger.error("Did you try to divide by zero")
logger.critical("Internet is down")
