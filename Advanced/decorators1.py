from functools import wraps


# def before():
#     print('Before function execution')

# def after():
#     print('After function execution')

# def func2(func,func1):
#     func()
#     print('Function 2')
#     func1()

# result = func2(before, after)

def login_required(dec_role=None):
    def decorator(func):
        #@wraps(func)
        def wrapper(role,*args, **kwargs):
            #print(func.__doc__)
            mapping = {
                'admin': 1,
                'user': 2
            }
            if dec_role is not None and role != dec_role:
                print('User not authorized')
                return
            print('Before function execution')

            result = func(role,mapping.get(role, 0),*args, **kwargs)
            print('After function execution')
            return result
        return wrapper
    return decorator


@login_required('admin')
def func3(role, mapping):
    '''This is function 3'''
    print('Function 3 mapping: ' + str(mapping))

print("" +func3.__doc__)



import time
from functools import update_wrapper

class RateLimit:
    def __init__(self, max_calls: int = 3, period: int = 300):
        self.max_calls = max_calls  # 3 calls
        self.period = period        # 300 seconds (5 minutes)
        self.user_calls = {}        # State: {user_id: [timestamp1, timestamp2, ...]}

    def __call__(self, func):
        def wrapper(user_id, *args, **kwargs):
            now = time.time()
            
            # 1. Get existing timestamps for this user
            timestamps = self.user_calls.get(user_id, [])
            
            # 2. Keep only timestamps within the last 5 minutes (300s)
            valid_timestamps = [t for t in timestamps if now - t < self.period]
            
            # 3. Check if the user has reached the limit of 3
            if len(valid_timestamps) >= self.max_calls:
                wait_time = int(self.period - (now - valid_timestamps[0]))
                return f"Rate limit exceeded for '{user_id}'. Try again in {wait_time}s."
            
            # 4. Record the new call timestamp and run the function
            valid_timestamps.append(now)
            self.user_calls[user_id] = valid_timestamps
            return func(user_id, *args, **kwargs)

        update_wrapper(wrapper, func)
        return wrapper

# Apply decorator: 3 calls allowed every 300 seconds (5 minutes)
@RateLimit(max_calls=3, period=300)
def get_dashboard(user_id):
    return f"Dashboard data loaded for {user_id}"

# --- Testing ---
# print(get_dashboard("user_1"))  # Call 1 -> Allowed
# print(get_dashboard("user_1"))  # Call 2 -> Allowed
# print(get_dashboard("user_1"))  # Call 3 -> Allowed
# print(get_dashboard("user_1"))  # Call 4 -> Blocked!

# print(get_dashboard("user_2"))  # Call 1 for user_2 -> Allowed (separate limit)
