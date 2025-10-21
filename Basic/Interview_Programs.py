import math


# 1 ####### Finding the Maximum Number in a List #####
numbers = [10, 24, 76, 23, 12]
print('max ', max(numbers))
numbers.sort()
print('Sort ', numbers[-1])

num_max = numbers[0]
for num in numbers:
    if num_max<num:
        num_max = num
print('loop ', num_max)

# 2 ##### Finding the Minimum Number in a List #####
numbers = [10, 24, 76, 23, 12]
print('min ', min(numbers))
numbers.sort()
print('Sort ', numbers[0])
#same above for loop example with min comparison (num_min>num)

# 3 ###### Writing Fibonacci Series ######
def generate_fibonacci(n):
    fib = [0,1]
    if n<=0:
        fib = []
    elif n==1:
        fib = [0]
    elif n==2:
        fib= fib
    else:
        for i in range(2,n):  
            fib.append(fib[-1] + fib[-2]) 
    return fib

n = 3
fib = generate_fibonacci(n)
print(fib) # Printing in List format

# Converting each number to string using List comprehension and map function
string = [str(e) for e in fib]
string = list(map(str, fib)) # Map applies a given function to all items in an iterable input
print(string) # Printing in String list format
print(', '.join(string)) # printing in comma separated string format


# 4 ######## Checking for Prime Number ##########
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:  # Skip even numbers greater than 2
        return False
    for i in range(3, int(n**0.5) + 1, 2):  # Check only odd divisors
        if n % i == 0:
            return False
    return True

number = 29
if is_prime(number):
    print(f"{number} is a prime number.")
else:
    print(f"{number} is not a prime number.")

# 5 #### Adding Two Lists Element-wise ########
import re
import time

lst1 = [1, 2, 3,4,5,6,7,8,9,10]
lst2 = [4, 5, 6,7,8,9,10,11,12,13] 

start_time = time.time() 
print(list(map(lambda x, y: x + y, lst1, lst2)))  # prints [5, 7, 9]
end_time = time.time()
print('Execution time for map and lambda: ', end_time - start_time)

start_time = time.time()
print([x + y for x, y in zip(lst1, lst2)])
end_time = time.time()
print('Execution time for List Comprehension: ', end_time - start_time)

## Output:
# [5, 7, 9, 11, 13, 15, 17, 19, 21, 23]
# Execution time for map and lambda:  9.441375732421875e-05
# [5, 7, 9, 11, 13, 15, 17, 19, 21, 23]
# Execution time for List Comprehension:  8.20159912109375e-05
    
# 6 ##### Comparing 2 strings for anagram #########
def are_anagrams(str1, str2):
    # Remove spaces and convert to lowercase
    str1 = str1.replace(" ", "").lower()
    str2 = str2.replace(" ", "").lower()
    # Sort the characters of both strings and compare
    return sorted(str1) == sorted(str2)  ##str1.sort() would not work as it returns None
string1 = "Listen"
string2 = "Silent"  
if are_anagrams(string1, string2):
    print(f'"{string1}" and "{string2}" are anagrams.')
else:
    print(f'"{string1}" and "{string2}" are not anagrams.')

# Alternative approach without using sorted()
def are_anagrams_alt(str1, str2):
    str1 = list(str1.replace(" ", "").upper())
    str2 = list(str2.replace(" ", "").upper())
    str1.sort(), str2.sort()
    return str1 == str2


# 7 ############ Palindrome ##########
def is_palindrome(s):
    s = "".join(filter(str.isalnum, s)).lower()  # Remove spaces,special character and convert to lowercase
    return s == s[::-1]  # Check if the string is equal to its reverse

def is_palindrome_alt(s):
    s = "".join(filter(str.isalnum, s)).lower()
    left, right = 0, len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

def is_palindrome(s):
    cleaned_s = "".join(filter(str.isalnum, s)).lower()
    length = len(cleaned_s)
    
    for i in range(length // 2):
        if cleaned_s[i] != cleaned_s[length - 1 - i]:
            return False
    return True
string = "A man, a plan, a canal: Panama"
if is_palindrome(string):
    print(f'"{string}" is a palindrome.')
else:
    print(f'"{string}" is not a palindrome.')


# 8 ###### Counting Special Characters in a String ##########
def count_special_characters(s):
    special_char_count = sum(1 for char in s if not char.isalnum() and not char.isspace())
    return special_char_count
def count_special_characters_reg_exp(s): ## Using Regular Expressions
    import re
    special_characters = re.findall(r'[^a-zA-Z0-9\s]', s)
    return len(special_characters)  

string = "Hello, World! @2024 #Python"
special_count = count_special_characters(string)
print(f'The number of special characters in the string is: {special_count}')


# 9 ###### Removing All Whitespace in a String ##########
def remove_whitespace(s):
    removed1 = "".join(s.split())
    removed2 = s.replace(" ", "")
    removed3 = re.sub(r'\s+', '', s)  # Using Regular Expressions
    return removed1, removed2, removed3

string = "  Hello,   World!  Welcome to   Python Programming.  "
no_whitespace1, no_whitespace2, no_whitespace3 = remove_whitespace(string)
print(f'String after removing whitespace : "{no_whitespace1}" ')

# 10 ###### Counting Special Characters in a String ##########
def count_special_chars_regex(s):
    special_chars1 = re.findall(r'[^a-zA-Z0-9\s]', s)
    special_chars2 = re.findall(r'[\W]', s) 
    special_chars3 = sum(1 if char in string.punctuation else 0 for char in s)
    return len(special_chars1), len(special_chars2), special_chars3