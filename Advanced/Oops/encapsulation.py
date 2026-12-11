'''Encapsulation
It refers to the bundling of data (attributes) and methods (functions) that operate on that data 
into a single unit, typically a class. Encapsulation helps to protect the internal state of an 
object from unintended interference and misuse by restricting access to its internal representation.

This prevents accidental changes to your data and hides the internal details of how your class works.'''


'''
Encapsulation provides several benefits:

Data Protection: Prevents accidental modification of data
Validation: You can validate data before setting it
Flexibility: Internal implementation can change without affecting external code
Control: You have full control over how data is accessed and modified '''


class EncapsulationExample:
    def __init__(self, name, age):
        self._name = name  # Protected attribute
        self.__age = age    # Private attribute

    # Getter method for age
    def get_age(self):
        return self.__age

    # Setter method for age
    def set_age(self, age):
        if isinstance(age, int) and age >= 0:
            self.__age = age
        else:
            raise ValueError("Age must be a non-negative integer.")


'''Name Mangling'''
'''It is a mechanism in Python that alters the name of private attributes to 
    prevent accidental access and modification from outside the class. 
    but we can still access it using the mangled name and it is not recommended to do so.'''
e1 = EncapsulationExample("Alice", 30)
print(e1._EncapsulationExample__age)  # Not recommended!

## Real world example of encapsulation
    ## Banking System
    ## Library Management System
    ## Api Development
    ## Cache Management
    ## Rate Limiting

from time import time
from typing import Dict
from urllib import Request
from http.client import HTTPException

class RateLimiter:
    def __init__(self, max_requests: int, window_seconds: int):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.cache: Dict[str, list] = {}  # key: client_id, value: timestamps list

    def is_allowed(self, client_id: str) -> bool:
        now = time()
        window_start = now - self.window_seconds

        # Initialize cache entry if missing
        if client_id not in self.cache:
            self.cache[client_id] = []

        # Remove timestamps outside the window
        self.cache[client_id] = [
            ts for ts in self.cache[client_id] if ts >= window_start
        ]

        # Check limit
        if len(self.cache[client_id]) < self.max_requests:
            self.cache[client_id].append(now)
            return True

        return False

# Allow 5 requests per 10 seconds per client
rate_limiter = RateLimiter(max_requests=5, window_seconds=10)

#@app.get("/data")
async def get_data(request: Request):
    client_ip = request.client.host

    if not rate_limiter.is_allowed(client_ip):
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded. Try again later."
        )

    return {"message": "Success", "client": client_ip}