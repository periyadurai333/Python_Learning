'''PEP 8 defines the official coding style for Python, aiming to improve readability, 
consistency, and maintainability across projects. '''

# 1. Indentation & Layout: 
''' Use 4 spaces per indentation level. Avoid mixing tabs and spaces.
    Limit lines to 79 characters (72 for comments/docstrings).
    Break long lines using implicit line continuation inside parentheses, brackets, or braces
    Surround top-level functions/classes with two blank lines, methods inside classes with one.
    No extra spaces inside parentheses/brackets/braces: func(a, b) not func( a , b ).
    One space around binary operators, but not for keyword arguments: x = 1, func(a=1).
    Avoid trailing whitespace.
'''

# 2. Naming Conventions:
''' Use descriptive names for variables, functions, classes, and modules.
    Use lowercase with underscores for functions and variables (e.g., my_function).
    Use CapitalizedWords for classes (e.g., MyClass).
    Use ALL_CAPS for constants (e.g., MAX_SIZE).
    Avoid single-character names except for counters or iterators.
'''

# 3. Comments and Docstrings:
''' Use comments to explain "why" something is done, not "what" is done.
    Use docstrings to document modules, classes, and functions.
    Inline comments should be separated by two spaces from code.
'''

# 4. Imports
''' Imports should usually be on separate lines.
    Place imports at the top of the file after module docstrings.
    Group in order: standard library, third-party, local imports, separated by blank lines.
    Avoid wildcard imports (from module import *).
    '''

# 5. Programming Practices
'''
    Compare to None with is / is not.
    Use isinstance() for type checks.
    Prefer ''.startswith() / ''.endswith() over slicing.
    Use with for resource management.
    Avoid bare except:; catch specific exceptions.
'''