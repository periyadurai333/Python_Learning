'''Context Managers are a way to allocate and release resources precisely 
when you want to. The most widely used example of context managers is the 
with statement. For example, the open() function is a context manager that 
automatically closes the file after you are done with it.

__enter__(): This method is called at the beginning of the with block and 
            is used to set up the resource.
__exit__(self, exc_type, exc_value, traceback): This method is called at 
            the end of the with block and is used to clean up the resource, 
            regardless of whether an exception occurred
    '''

## Built-in Context Managers ##
#File Handling using Context Managers

with open('example.txt', 'w') as file:
    file.write('Hello, World!')

#Threading Lock using Context Managers
import threading

lock = threading.Lock()

with lock:
    # Critical section
    pass

## Custom Context Managers ##

#Using a Class
'''This pattern ensures that the database connection is properly closed, 
even if an error occurs during database operations'''
class DatabaseConnection:
    def __enter__(self):
        self.connection = self.connect_to_database()
        return self.connection
    def __exit__(self, exc_type, exc_value, traceback):
        self.connection.close()

with DatabaseConnection() as db:
    # Use the database connection
    pass

#Using a Function with contextlib
'''Python's contextlib module provides a simpler way to create context managers 
    using the @contextmanager decorator.
    This approach allows you to write context managers using generator functions, 
    making the code cleaner and easier to read'''
from contextlib import contextmanager

def connect_to_database():
    # Simulate database connection
    class Connection:
        def close(self):
            print("Connection closed")
    return Connection()

@contextmanager
def database_connection():
    connection = connect_to_database()
    try:
        yield connection
    finally:
        connection.close()

with database_connection() as db:
    # Use the database connection
    pass


'''

Copilot Search Branding

Like

Dislike
Context managers in Python provide a convenient way to manage resources, ensuring proper setup and cleanup, even in the presence of errors.
What is a Context Manager?
A context manager is an object that defines a runtime context for executing a block of code. It is typically used with the with statement, which ensures that resources are properly managed. The two main methods that a context manager must implement are:

__enter__(): This method is called at the beginning of the with block and is used to set up the resource.
__exit__(self, exc_type, exc_value, traceback): This method is called at the end of the with block and is used to clean up the resource, regardless of whether an exception occurred 
GeeksforGeeks
GeeksforGeeks
+1
.
Built-in Context Managers
File Handling: The most common use of context managers is for file operations. Using a context manager ensures that files are properly closed after their suite finishes, even if an error occurs.
Python

Copy
with open('data.txt', 'r') as file:
    data = file.read()
# File is automatically closed after the block
This eliminates the need for explicit file.close() calls, reducing the risk of resource leaks 
Python Tutorial
Python Tutorial
+1
.
Thread Locking: Context managers can also be used for thread synchronization. For example, using a lock to ensure that only one thread can access a critical section of code at a time:
Python

Copy
import threading
lock = threading.Lock()
with lock:
    # Critical section of code
    print("This code is executed under lock protection.")
# Lock is automatically released after the block
This ensures that the lock is released even if an exception occurs within the block 
DataCamp
DataCamp
.
Custom Context Managers
You can create your own context managers by defining a class with __enter__ and __exit__ methods. Here’s an example of a custom context manager that manages a database connection:

Python

Copy
class DatabaseConnection:
    def __enter__(self):
        self.connection = self.connect_to_database()
        return self.connection
    def __exit__(self, exc_type, exc_value, traceback):
        self.connection.close()
with DatabaseConnection() as db:
    # Use the database connection
    pass
# Connection is automatically closed after the block
This pattern ensures that the database connection is properly closed, even if an error occurs during database operations 
GeeksforGeeks
GeeksforGeeks
+1
.

Using the @contextmanager Decorator
Python's contextlib module provides a simpler way to create context managers using the @contextmanager decorator. Here’s an example:

Python

Copy
from contextlib import contextmanager
@contextmanager
def managed_resource():
    resource = acquire_resource()
    try:
        yield resource
    finally:
        release_resource(resource)
with managed_resource() as res:
    # Use the resource
    pass
# Resource is automatically released after the block
This approach allows you to write context managers using generator functions, making the code cleaner and easier to read 
readmedium.com
readmedium.com
.

Conclusion
Context managers are a powerful feature in Python that help manage resources efficiently 
and safely. They simplify code by handling setup and teardown automatically, 
reducing the risk of resource leaks and making your code cleaner and more maintainable. 
Whether using built-in context managers or creating custom ones, they are essential 
for robust Python programming.
'''