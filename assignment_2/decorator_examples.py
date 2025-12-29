# Decorator Examples

import time
from functools import wraps

# 1. Timing decorator to calculate execution time
print("1. Timing decorator example:")
def timing_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        total_time = end_time - start_time
        print(f"Function '{func.__name__}' took {total_time:.6f} seconds to execute")
        return result
    return wrapper

@timing_decorator
def append_numbers():
    """Appends numbers from 1 to 1000 to a list"""
    numbers = []
    for i in range(1, 1001):
        numbers.append(i)
    return numbers

result = append_numbers()
print(f"List length: {len(result)}")
print()

# 2. Parameterized retry decorator
print("2. Retry decorator example:")
def retry(max_attempts):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts:
                        print(f"Function '{func.__name__}' failed after {max_attempts} attempts: {e}")
                        raise
                    print(f"Attempt {attempt} failed, retrying...")
        return wrapper
    return decorator

@retry(3)
def may_fail(name):
    print(f"Hello, {name}!")

may_fail("Alice")
print()

# 3. Validate positive decorator
print("3. Validate positive decorator example:")
def validate_positive(func):
    @wraps(func)
    def wrapper(x):
        if x <= 0:
            raise ValueError(f"Argument must be positive, got {x}")
        return func(x)
    return wrapper

@validate_positive
def square_root(x):
    return x ** 0.5

try:
    result = square_root(16)
    print(f"Square root of 16: {result}")
    result = square_root(-4)
except ValueError as e:
    print(f"Error: {e}")
print()

# 4. Cache decorator
print("4. Cache decorator example:")
def cache(func):
    cache_dict = {}
    @wraps(func)
    def wrapper(*args, **kwargs):
        # Create a key from function arguments
        key = str(args) + str(sorted(kwargs.items()))
        if key in cache_dict:
            print("Returning cached result...")
            return cache_dict[key]
        result = func(*args, **kwargs)
        cache_dict[key] = result
        return result
    return wrapper

@cache
def expensive_computation(x):
    print("Performing computation...")
    return x * x

print("First call:")
result1 = expensive_computation(5)
print(f"Result: {result1}")
print("Second call (should use cache):")
result2 = expensive_computation(5)
print(f"Result: {result2}")
print()

# 5. Requires permission decorator
print("5. Requires permission decorator example:")
def requires_permission(permission):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Assuming the first argument is the user dictionary
            if len(args) > 0 and isinstance(args[0], dict):
                user = args[0]
                if permission in user.get('permissions', []):
                    return func(*args, **kwargs)
                else:
                    print("Access denied")
                    return None
            else:
                print("Access denied: Invalid user")
                return None
        return wrapper
    return decorator

@requires_permission('admin')
def delete_user(user, user_id):
    print(f"User {user_id} deleted by {user['name']}")

user1 = {'name': 'Alice', 'permissions': ['admin']}
user2 = {'name': 'John', 'permissions': ['dev']}
user3 = {'name': 'Kurt', 'permissions': ['test']}

print("Attempting to delete user with user1 (admin):")
delete_user(user1, 123)
print("Attempting to delete user with user2 (dev):")
delete_user(user2, 456)
print("Attempting to delete user with user3 (test):")
delete_user(user3, 789)

print()
print("Execution completed")
