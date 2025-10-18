## Data Types
my_integer = 10 # Integer
my_float = 10.5 # Float 
my_string = "Hello, World!" # String    
my_boolean = True # Boolean
my_complex = 3 + 4j # Complex Number
my_none = None # NoneType

## conversion between data types
int_to_float = float(my_integer)  # Converts float
float_to_int = int(my_float)      # Converts integer
int_to_string = str(my_integer)    # Converts string

            ##### Operators #####
# Arithmetic Operators
sum_result = my_integer + my_float  # Addition
diff_result = my_float - my_integer  # Subtraction
mult_result = my_integer * 2         # Multiplication
div_result = my_float / 2            # Division
floor_div_result = my_float // 2     # Floor Division
mod_result = my_integer % 3          # Modulus
exp_result = my_integer ** 2         # Exponentiation
complex_conjugate = my_complex.conjugate()  # Complex Conjugate

# Comparison Operators
is_equal = (my_integer == 10)        # Equal to
is_not_equal = (my_float != 10.5)    # Not equal to
is_greater = (my_integer > 5)        # Greater than
is_less = (my_float < 20.0)          # Less than
is_greater_equal = (my_integer >= 10) # Greater than or equal to
is_less_equal = (my_float <= 10.5)    # Less than or equal to

# Logical Operators
and_result = (my_integer > 5 and my_float < 20.0) # Logical AND
or_result = (my_integer < 5 or my_float < 20.0)  # Logical OR
not_result = not (my_integer > 5)                 # Logical NOT

# Compound Assignment Operators (All Arithmetic operators can be used)
my_integer += 5  # Equivalent to my_integer = my_integer + 5
my_float *= 2    # Equivalent to my_float = my_float * 2   

# Conditional operators
if my_integer > my_float:
    comparison_result = "Integer is greater"
elif my_integer < my_float:
    comparison_result = "Float is greater"
else:
    comparison_result = "Both are equal"

    # We can write it in one line as well
comparison_result = ("Integer is greater" if my_integer > my_float else
                     "Float is greater" if my_integer < my_float else
                     "Both are equal")

    # We can write Nested if-else as well and Write with expressions too


# Conditional (Ternary) Operator
max_value = my_integer if my_integer > my_float else my_float  # Ternary operation


# Membership Operators
my_list = [1, 2, 3, 4, 5]   # List
is_in = (3 in my_list)      # Membership IN


                ##### Loops #####
# For Loop
for i in range(5):
    print(i)
else:     #  The else part is executed if and only if all items in the sequence are processed
    print("Loop ended")      # Executed after the loop ends

# While Loop
count = 0
while count < 5:            # Loop until count is less than 5
    print(count)
    count += 1

# Break and Continue
for i in range(10):
    if i == 5:
        break               # Exit loop when i is 5
    if i % 2 == 0:
        continue            # Skip even numbers
    print(i)                # Print odd numbers less than 5