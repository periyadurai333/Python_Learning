string_1 = 'Good'
string_2 = "day"
title = 'The Good, The Bad, and the Ugly'


### Length of a string
string_length = len(string_1)

###Accessing characters - string_name[start:end:step]
first_character = string_1[0]
last_character = string_1[-1]

## String Operations
## Concatenation of two strings
string_3 = string_1 + string_2

##Repeating Strings
repeat_string = '*' * 10

##Slicing Strings
splitted_string = title.split(',')

##Counting string occurrences
counting_occurrences = title.count('The')

##Replacing substrings
replaced_string = title.replace('Good', 'Great')

##Finding substrings
finding_substring = title.find('Bad')

##Changing case
upper_case = string_1.upper()   
lower_case = string_2.lower()
title_case = title.title()

##stripping whitespace
whitespace_string = '   Hello World!   '    
stripped_string = whitespace_string.strip()

##Checking string start and end
starts_with = title.startswith('The')   
ends_with = title.endswith('Ugly')

##Checking substring presence
contains_substring = 'Bad' in title
not_contains_substring = 'Awesome' not in title

##String formatting - fstrings (Python 3.6+)
name = 'Alice'
age = 30    
formatted_string = f'{name} is {age} years old.'

##Other string methods
capitalized_string = string_1.capitalize()
swapped_case = string_2.swapcase()

##String checking methods
is_alpha = string_1.isalpha()
is_digit = '123'.isdigit()
is_space = '   '.isspace()
is_lower = string_2.islower()
is_upper = string_1.isupper()
is_title = title.istitle()
is_alnum = 'GoodDay123'.isalnum()
is_printable = 'Hello\nWorld'.isprintable()
is_identifier = 'variable_name'.isidentifier()
is_ascii = 'Hello'.isascii()
is_numeric = '12345'.isnumeric()
is_decimal = '123.45'.isdecimal()
is_casefold = 'Hello'.casefold()
is_bytes = isinstance(b'byte_string', bytes)

print(swapped_case)