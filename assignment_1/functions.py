# ============================================================================
# FUNCTION EXERCISES
# ============================================================================

# Objective: Define a function calculate_area that calculates the area of a rectangle and return the result. If no width is provided, it defaults to 10.
# Task: Write a function that calculates the area of a rectangle with default width of 10.

def calculate_area(length, width=10):
    """Calculate the area of a rectangle.
    
    Args:
        length: The length of the rectangle
        width: The width of the rectangle (defaults to 10)
    
    Returns:
        The area of the rectangle (length * width)
    """
    return length * width

# Test the function
print("1. Calculate Area Function:")
print(f"Area with length=5, width=3: {calculate_area(5, 3)}")
print(f"Area with length=7 (default width=10): {calculate_area(7)}")


# Objective: Write a recursive function to compute the factorial of a non-negative integer.
# Task: Implement a recursive factorial function.

def factorial(n):
    """Compute the factorial of a non-negative integer using recursion.
    
    Args:
        n: A non-negative integer
    
    Returns:
        The factorial of n (n!)
    
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

# Test the function
print("\n2. Recursive Factorial Function:")
print(f"Factorial of 5: {factorial(5)}")
print(f"Factorial of 0: {factorial(0)}")
print(f"Factorial of 7: {factorial(7)}")


# Objective: Write a function that takes one parameter as a string and reverse it and return.
# Task: Create a function to reverse a string.

def reverse_string(s):
    """Reverse a string and return the result.
    
    Args:
        s: A string to reverse
    
    Returns:
        The reversed string
    """
    return s[::-1]

# Test the function
print("\n3. Reverse String Function:")
test_string = "Hello, World!"
reversed_result = reverse_string(test_string)
print(f"Original string: {test_string}")
print(f"Reversed string: {reversed_result}")


# Objective: Write a Python function that takes two parameters as lists and to sum all the numbers in a list.
# Task: Create a function that takes two lists and sums all numbers in both lists.
# a = [8, 2, 3, 0, 7], b = [3, -2, 5, 1] and return a value.

def sum_lists(list1, list2):
    """Sum all numbers from two lists and return the total.
    
    Args:
        list1: First list of numbers
        list2: Second list of numbers
    
    Returns:
        The sum of all numbers from both lists
    """
    total = sum(list1) + sum(list2)
    return total

# Test the function
a = [8, 2, 3, 0, 7]
b = [3, -2, 5, 1]
sum_result = sum_lists(a, b)
print("\n4. Sum Lists Function:")
print(f"List a: {a}")
print(f"List b: {b}")
print(f"Sum of all numbers in both lists: {sum_result}")


# Objective: Write a Python function that takes a list and returns a new list with distinct and sorted elements from the first list.
# Task: Create a function that returns distinct, sorted elements.
# a = [4,1,2,3,3,1,3,4,5,1,7]
# Output = [1,2,3,4,5,7]

def distinct_sorted(lst):
    """Return a new list with distinct and sorted elements from the input list.
    
    Args:
        lst: A list of elements
    
    Returns:
        A new list containing distinct elements sorted in ascending order
    """
    return sorted(list(set(lst)))

# Test the function
a = [4, 1, 2, 3, 3, 1, 3, 4, 5, 1, 7]
result = distinct_sorted(a)
print("\n5. Distinct Sorted Function:")
print(f"Original list: {a}")
print(f"Distinct and sorted list: {result}")
