''' 
Python type hints allow developers to annotate variables, function parameters, 
and return values with expected types to improve code readability and enable static type checking

Type hints are optional annotations in Python that specify the expected type of a variable or 
function argument. They do not affect runtime behavior, as Python remains dynamically typed, 
but they help developers and tools catch type-related errors before execution
'''

#Install the mypy package to check for type errors in your code. You can install it using pip:
#    pip install mypy
#   mypy test.py

## Variable Annotations
age:int=25

## Function Annotations
'''name:str -> Argument type annotation'''
''' ->str after function name -> return type annotations'''
def greet(name:str)->str:
    return f"Hello, {name}!"

print(greet(123))  


## Using Type Hints with Collections
from typing import List, Dict, Tuple, Union, Literal, Final

names: List[str] = ["Alice", "Bob", "Charlie",12]
person: Dict[str, int] = {"Alice": 25, "Bob": 30, "Charlie": 35}
coordinates: Tuple[float, float] = (10.5, 20.8)

## Example error & Success
'''type_hints.py:26: error: List item 3 has incompatible type "int"; expected "str"  [list-item]
Found 1 error in 1 file (checked 1 source file)'''

'''Success: no issues found in 1 source file'''



## Adding type hints for multiple types
def add(x: Union[int, float], y: Union[int, float]) -> Union[int, float]:
    return x + y

## Type aliases 
'''Python allows you to assign an alias to a type and use the alias for type hintings.'''

number = Union[int, float]

def add1(x: number, y: number) -> number:
    return x + y

## Literal types
'''It accepts only specific values for a variable or function argument.'''
def set_mode(mode: Literal['read', 'write']) -> None:
    print(f"Setting mode to {mode}")

set_mode('write')


## Final types
'''Final types are used to indicate that a variable should not be reassigned after its initial assignment.
This can be useful for constants or values that should remain unchanged throughout the program.'''
HTTPS : Final[bool] = True
HTTPS= False
print(HTTPS )



'''
Type Alias	Built-in Type
List	    list
Tuple	    tuple
Dict	    dict
Set	        set
Frozenset	frozenset
Sequence	For list, tuple, and any other sequence data type.
Mapping	For dictionary (dict), set, frozenset, and any other mapping data type
ByteString	bytes, bytearray, and memoryview types.
'''

## Benefits
'''
Improved readability: Makes code easier to understand.
Early error detection: Catch type errors before runtime.
Better IDE support: Enables autocompletion and type-aware suggestions.
Gradual typing: You can add type hints incrementally to existing code'''