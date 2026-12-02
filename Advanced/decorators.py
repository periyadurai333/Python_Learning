'Decorators '

'''The Decorator Design Pattern is a structural pattern that 
lets you dynamically add behavior to individual objects 
without changing other objects of the same class. 
It uses decorator classes to wrap concrete components, 
making functionality more flexible and reusable.

*Wraps existing objects using decorator classes to add new behavior at runtime.
*Extends functionality without modifying original code, following the open/closed principle.
'''

'Real-world production applications'
'''
    Routing, 
    Authentication, 
    Caching, 
    Logging, 
    Retrying failed operations
    Class-Based Decorators
    Function Registration (How FastAPI @app.get Works!)
    '''
from functools import wraps
import time
from cachetools.func import ttl_cache
from fastapi import APIRouter, Request

router = APIRouter()

'Examples - Routing'

'''
    In web frameworks(FastAPI, Flask, Django), decorators are used to define routes for HTTP requests. 
    For example, in Flask , you can use the @app.route decorator 
    to specify the URL endpoint for a view function.
'''
@router.get('/home')
async def home():
    return "Welcome to the Home Page!"

'Examples - Authentication'

'''
    Decorators can be used to implement authentication and authorization mechanisms. 
    For instance, you can create a decorator that checks if a user is logged in 
    before allowing access to certain routes or functions.
'''
def login_required(func):
    @wraps(func)
    async def wrapper(request: Request, *args, **kwargs):
        if not request.headers.get("Authorization", ""):
            return "Access denied. Please log in."
        return await func(request, *args, **kwargs)
    return wrapper


@router.get('/dashboard')
@login_required
async def dashboard(request: Request):    
    return count_1000()

@ttl_cache(maxsize=1, ttl=60)
def count_1000():
    count = 0
    time.sleep(2)
    for i in range(1000):
        count += 1
    return count

