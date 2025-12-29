# Exception Handling Examples

# 1. Handling ZeroDivisionError when dividing by zero
print("1. Handling ZeroDivisionError:")
a = 10
b = 0
try:
    result = a / b
    print(f"Result: {result}")
except ZeroDivisionError as e:
    print(f"Error: Cannot divide by zero - {e}")

print()

# 2. Handling IndexError when accessing out-of-range index
print("2. Handling IndexError:")
my_list = [1, 2, 3]
try:
    print(my_list[5])
except IndexError as e:
    print(f"Error: Index out of range - {e}")

print()

# 3. Corrected safe_divide function with appropriate exception handling
print("3. Safe divide function with exception handling:")
def safe_divide(a, b):
    try:
        result = a / b
        print(f"Result: {result}")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero")
    except TypeError as e:
        print(f"Error: Invalid type for division - {e}")

# Test cases
safe_divide(1, 0)
safe_divide(1, "a")

print()
print("Execution completed")
