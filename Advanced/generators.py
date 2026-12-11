'''Generators are a simple and powerful tool for creating iterators. 
They are written like regular functions but use the yield statement whenever they want to return data. 
Each time next() is called on it, the generator resumes where it left off 
(it remembers all the data values and which statement was last executed). 
An example of a generator function that yields numbers from 1 to n is shown below.'''

def generate_numbers(n):
    for i in range(1, n + 1):
        yield i

# Example usage
for num in generate_numbers(5):
    print(num)  # Output: 1, 2, 3, 4, 5