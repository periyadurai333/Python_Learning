        ### Lists ###
# List Creation
my_list = [1, 2, 3]   #Index 0, 1, 2
my_list2 = []         #Empty list
my_list3 = list()     #Empty list using list() function

l1 = [1, 43.5, 'name', True]
l2 = ['apple', 'orange', 31]
root_list = ['John', l1, l2, 'Denise'] #Nested list

# Converting Set/Tuple/Dictionary to list
my_list4 = list((1, 2, 3))        #From tuple
my_list5 = list({1, 2, 3})        #From set
my_list6 = list({'a': 1, 'b': 2}) #From dictionary (only keys are taken)

# Adding elements to a list
l1.append(4)            #Adds 4 at the end
l1.insert(1, l2)        #Inserts l2 at index 1
l1.extend(l2)           #Extends list by adding elements from another l2 list
l1 += l2                #Extends list using += operator
l1[len(l1):] = l2       #Extends list by adding elements from another

# Removing elements from a list
l1.remove(43.5)         #Removes first occurrence of 43.5
l1.pop()                #Removes and returns last element
l1.pop(1)               #Removes and returns element at index 1
del l1[0]               #Deletes element at index 0
l1.clear()              #Removes all elements from the list

# Repeating lists
repeated_list = my_list * 2   #Creates a new list with elements repeated

# Accessing list elements
print(my_list[0])     #Output: 1
print(my_list[-1])    #Output: 3, negative index counts from the end
print(my_list[0:2])   #Output: [1, 2], slicing
print(my_list[::2])   #Output: [1, 3], slicing with step
print(my_list[::-1])  #Output: [3, 2, 1], reversing a list

# Iterating through a list
for item in my_list:                    # Iterating through each item
        print(item)
for index, value in enumerate(my_list): # Iterating with index
        print(f"Index: {index}, Value: {value}")
for index in range(len(my_list)):       # Iterating using index
        print(f"Index: {index}, Value: {my_list[index]}")

# List membership
print(2 in my_list)          #Output: True
print(5 not in my_list)      #Output: True

# List sorting
my_list.sort()                         # Sorts the list in place
my_list.sort(reverse=True)             # Sorts the list in descending order
my_sorted_list = sorted(my_list)       # Returns a new sorted list
my_sorted_list_desc = sorted(my_list, reverse=True) # Returns a new sorted list in descending order

# List comprehension
squared = [x**2 for x in my_list]       # Creates a new list with squares of elements
even_numbers = [x for x in my_list if x % 2 == 0]  # Creates a new list with even numbers

################################################################################
        ### Tuples ###
# Tuples creation
my_tuple = (1, 2, 3)            #Index 0, 1, 2
my_tuple3 = (1,)                #Index 0, single element tuple needs a comma

# Converting list/Set/Dictionary to tuple
my_tuple2 = tuple(my_list)      #For other conversion Same as List options

# Accessing tuple elements - Same as List options
print(my_tuple[0])              #Output: 1

# Iterating through a tuple - Same as List options
for item in my_tuple:
    print(item)

# Tuple unpacking
a, b, c = my_tuple

# Tuple Comprehension (actually creates a generator)
squared_tuple = (x**2 for x in my_tuple)         # Creates a generator
print('Squared Tuples',(squared_tuple))          #Output: <generator object ...>
print('List from generator',list(squared_tuple)) #Output: [1, 4, 9]

################################################################################
        ### Sets ###
# Set creation
my_set = {1, 2, 3}            #Unordered collection of unique elements
my_set2 = set()               #Empty set

# Converting list/Tuple/Dictionary to set
my_set3 = set(my_list)        #For other conversion Same as List options

# Adding elements to a set
my_set.add(4)                 #Adds 4 to the set, Adds only one element at a time       
my_set.update({7, 8})         #Adds multiple elements to the set, it may be list, tuple, dict or another set

# Removing elements from a set
my_set.remove(2)              #Removes 2 from the set, raises KeyError if not found
my_set.discard(5)             #Removes 5 from the set if present, does nothing if not found
my_set.pop()                  #Removes and returns the removed element from the set    
my_set.clear()                #Removes all elements from the set

# Set operations
set_a = {1, 2, 3}
set_b = {3, 4, 5}
union_set = set_a | set_b               #Union {1,2,3,4,5}
intersection_set = set_a & set_b        #Intersection {3}
difference_set = set_a - set_b          #Difference {1,2}
symmetric_diff_set = set_a ^ set_b      #Symmetric Difference {1,2,4,5}

# Set membership - Same as List options
print(2 in set_a)          #Output: True
print(5 not in set_a)      #Output: True

# Iterating through a set - Same as List options
for item in my_set:
        print(item)

# Set comprehension
squared_set = {x**2 for x in my_set}    # Creates a new set with squares of elements

#########################################################################################
        ### Dictionaries ###
# Dictionary creation
my_dict = {'a': 1, 'b': 2, 'c': 3}              #Key-Value pairs
my_dict2 = dict()                               #Empty dictionary
my_dict3 = dict(a=1, b=2, c=3)                  #Using dict() function
my_dict4 = dict([('a', 1), ('b', 2)])           #Using list of tuples
my_dict5 = dict((['a', 1], ['b', 2]))           #Using tuple of lists
my_dict6 = dict.fromkeys(['a', 'b', 'c'], 0)    #Creates keys with default value 0

# Converting list/Tuple/Set to dictionary
my_dict6 = dict(zip(['a', 'b', 'c'], [1, 2, 3])) #Using zip to pair keys and values

# Adding/Updating elements in a dictionary
my_dict['d'] = 4                      #Adds key 'd' with value 4
my_dict.update({'b': 20, 'e': 5})     #Updates key 'b' and adds key 'e'
my_dict.update(f=6, g=7)              #Updates/Adds multiple key-value pairs

# Removing elements from a dictionary
removed_value = my_dict.pop('a')      #Removes key 'a' and returns its value
removed_item = my_dict.popitem()      #Removes and returns the last inserted key-value pair
del my_dict['b']                      #Deletes key 'b'  
my_dict.clear()                       #Removes all elements from the dictionary

# Accessing dictionary elements
value_a = my_dict['a']                #Accessing value for key 'a', raises KeyError if not found
value_c = my_dict.get('c')            #Returns value for key 'c', None if not found
value_d = my_dict.get('d', 0)         #Returns value for key 'd', 0 if not found
keys = my_dict.keys()                 #Returns a view of keys
values = my_dict.values()             #Returns a view of values   
items = my_dict.items()               #Returns a view of key-value pairs

# Iterating through a dictionary
for key, value in my_dict.items():     # Iterating through key-value pairs
        print(f"Key: {key}, Value: {value}")
for key in my_dict:                    # Iterating through keys
        print(f"Key: {key}, Value: {my_dict[key]}")
for value in my_dict.values():         # Iterating through values
        print(f"Value: {value}")

# Dictionary membership
print('a' in my_dict)          #Output: False   
print('z' not in my_dict)      #Output: True

# Dictionary comprehension
squared_dict = {k: v**2 for k, v in my_dict.items()} # Creates a new dictionary with squared values

# Dictionary with complex data types as values
complex_dict = {
    'numbers': [1, 2, 3],      # List as value
    'info': {'name': 'Alice', 'age': 30}, # Nested dictionary as value
    'is_active': True           # Boolean as value
}


########################################################################################
            ## Collection function
# Length of a collection
print(len(my_list))      #Output: 3

# Counting occurrences of an element in a collection
print(my_list.count(2))  #Output: 1

# Minimum and Maximum value in a collection
print(min(my_list))      #Output: 1
print(max(my_list))      #Output: 3

# Sum of all elements in a collection
print(sum(my_list))      #Output: 6


# Sorting a collection
print(sorted(my_list))   #Output: [1, 2, 3] 
print(sorted(my_list, reverse=True)) #Output: [3, 2, 1]

# Reversing a collection
print(reversed(my_list)) #Output: <list_reverseiterator object at ...>
print(list(reversed(my_list))) #Output: [3, 2, 1]

# Filter, Map, Reduce in collection
even_numbers = list(filter(lambda x: x % 2 == 0, my_list))  #Output: [2]
squared_numbers = list(map(lambda x: x**2, my_list))        #Output: [1, 4, 9]
my_list2 = [4, 5, 6]
result = list(map(lambda x, y: x + y, my_list, my_list2))   #Output: [5, 7, 9] => Element-wise addition

from functools import reduce
product = reduce(lambda x, y: x * y, my_list)               #Output: 6 => Product of all elements