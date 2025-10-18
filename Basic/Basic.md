**Dynamic Typing**
    That is the type of the data held by a variable can Dynamically change as the program executes
my_variable = 'John'
print(my_variable)
my_variable = 42
print(my_variable)
my_variable = True
print(my_variable)

**Naming Conventions**
• be all lowercase,
• be in general more descriptive than variable names such as a or b
• with individual words separated by underscores as necessary 

**String**
• a character is anything you can type on the keyboard in one keystroke
• strings are immutable. Immutable means that once a
string has been created it cannot be changed. 
• single or double quotes can be used to define a string

**Collection**
    A collection is a single object representing a group of objects (such as a list or dictionary). Collections may also be referred to as containers (as they contain other objects). These collection classes are often used as the basis for more complex or application specific data structures and data types. These collection types support various types of data structures (such as lists and maps) and ways to process elements within those structures.

  **Lists** Lists hold a collection of objects that are ordered and mutable (changeable), they are indexed and allow duplicate members.
  **Tuples** A Tuple represents a collection of objects that are ordered and immutable (cannot be modified). Tuples allow duplicate members and are indexed.
  **Sets** Sets are a collection that is unordered and unindexed. They are mutable (changeable) but do not allow duplicate values to be held and don not allow to modify existing value.
  **Dictionary** A dictionary is an unordered collection that is indexed by a key which references a value. The value is returned when the key is provided. No duplicate keys are allowed. Duplicate values are allowed. Dictionaries are mutable containers.

**List Functions**
Method                              Description
append()                            Adds an element at the end of the list
clear()                             Removes all the elements from the list
copy()                              Returns a copy of the list
count()                             Returns the number of elements with the specified value
extend()                            Add the elements of a list (or any iterable), to the end of the current list
index()                             Returns the index of the first element with the specified value
insert()                            Adds an element at the specified position
pop()                               Removes the element at the specified position
remove()                            Removes the item with the specified value
reverse()                           Reverses the order of the list
sort()                              Sorts the list

**Set Functions**
Method                              Description
add()                               Adds an element to the set
clear()                             Removes all the elements from the set
copy()                              Returns a copy of the set
difference()                        Returns a set containing the difference between two or more set
difference_update()                 Removes the items in this set that are also included in another set
discard()                           Remove the specified item
intersection()                      Returns a set, that is the intersection of two other sets
intersection_update()               Removes the items in this set that are not present in other specified set(s)
isdisjoint()                        Returns whether two sets have a intersection or not
issubset()                          Returns whether another set contains this set or not
issuperset()                        Returns whether this set contains another set or not
pop()                               Removes an element from the set
remove()                            Removes the specified element
symmetric_difference()              Returns a set with the symmetric differences of two sets
symmetric_difference_update()       inserts the symmetric differences from this set and another
union()                             Return a set containing the union of sets
update()                            Update the set with the union of this set and others

**Dictionary Functions**
Method                              Description
clear()                             Removes all the elements from the dictionary
copy()                              Returns a copy of the dictionary
fromkeys()                          Returns a dictionary with the specified keys and values
get()                               Returns the value of the specified key
items()                             Returns a list containing the tuple for each key value pair
keys()                              Returns a list containing the dictionary’s keys
pop()                               Removes the element with the specified key
popitem()                           Removes the last inserted key-value pair
setdefault()                        Returns the value of the specified key. If the key does not exist: 
                                        insert the key, with the specified value
update()                            Updates the dictionary with the specified key-value pairs
values()                            Returns a list of all the values in the dictionary


**Module**
Modules refer to a file containing Python statements and definitions. A file containing Python code, for example: example.py, is called a module, and its module name would be example. We use modules to break down large programs into small manageable and organized files. Furthermore, modules provide reusability of code.

Accessing module
  import example as ex
  ex.greet()