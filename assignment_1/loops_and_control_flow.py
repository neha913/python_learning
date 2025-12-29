# ============================================================================
# FOR LOOP EXERCISES
# ============================================================================

# Objective: Check if a number is even or odd using user input.
# Task: Write a program that takes the input from the user and checks if a number is even or odd.

number = int(input("Enter a number to check if it's even or odd: "))
if number % 2 == 0:
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")


# Objective: Reverse a string using a for loop and check if it is a palindrome.
# Task: Reverse a string using a for loop and check it is a palindrome. - Strings = "civic", "hello"

def reverse_string(s):
    """Reverse a string using a for loop."""
    reversed_str = ""
    for char in s:
        reversed_str = char + reversed_str
    return reversed_str

def is_palindrome(s):
    """Check if a string is a palindrome."""
    reversed_str = reverse_string(s)
    return s == reversed_str

# Test with "civic"
string1 = "civic"
reversed1 = reverse_string(string1)
is_pal1 = is_palindrome(string1)
print(f"\nString: {string1}")
print(f"Reversed: {reversed1}")
print(f"Is palindrome: {is_pal1}")

# Test with "hello"
string2 = "hello"
reversed2 = reverse_string(string2)
is_pal2 = is_palindrome(string2)
print(f"\nString: {string2}")
print(f"Reversed: {reversed2}")
print(f"Is palindrome: {is_pal2}")


# Objective: Generate the first N numbers of the Fibonacci sequence.
# Task: Using the input from the user, Generate the first N numbers of the Fibonacci sequence.

n = int(input("\nEnter the number of Fibonacci numbers to generate: "))
fibonacci_sequence = []

if n >= 1:
    fibonacci_sequence.append(0)
if n >= 2:
    fibonacci_sequence.append(1)

for i in range(2, n):
    next_fib = fibonacci_sequence[i-1] + fibonacci_sequence[i-2]
    fibonacci_sequence.append(next_fib)

print(f"First {n} Fibonacci numbers: {fibonacci_sequence}")


# Objective: Find two values from a list that add up to a target sum.
# Task: From list [1,2,3,4,5]. Write code to find two values from the list when added the result is 9.
# Expected output: [4, 5]

numbers = [1, 2, 3, 4, 5]
target_sum = 9
result = []

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target_sum:
            result = [numbers[i], numbers[j]]
            break
    if result:
        break

print(f"\nList: {numbers}")
print(f"Target sum: {target_sum}")
print(f"Two values that add up to {target_sum}: {result}")


# ============================================================================
# WHILE LOOP EXERCISES
# ============================================================================

# Objective: Print all even numbers between 1 and 20 using a while loop.
# Task: Print all even numbers between 1 and 20 using a while loop.

print("\nEven numbers between 1 and 20:")
num = 1
while num <= 20:
    if num % 2 == 0:
        print(num, end=" ")
    num += 1
print()  # New line after printing


# ============================================================================
# BREAK STATEMENT EXERCISES
# ============================================================================

# Objective: Find the first occurrence of a number in a list and stop further searching.
# Task: Find the first occurrence of a number in a list and stop further searching.
# numbers = [10, 20, 30, 40, 50]
# search_for = 30

numbers = [10, 20, 30, 40, 50]
search_for = 30
found_index = None

print(f"\nSearching for {search_for} in list: {numbers}")
for i, num in enumerate(numbers):
    if num == search_for:
        found_index = i
        print(f"Found {search_for} at index {i}")
        break  # Stop searching after first occurrence

if found_index is None:
    print(f"{search_for} not found in the list")


# ============================================================================
# CONTINUE STATEMENT EXERCISES
# ============================================================================

# Objective: Print only the odd numbers from 1 to 10 using continue statement.
# Task: Using continue statement, print only the odd numbers from 1 to 10.

print("\nOdd numbers from 1 to 10:")
for i in range(1, 11):
    if i % 2 == 0:
        continue  # Skip even numbers
    print(i, end=" ")
print()  # New line after printing


# ============================================================================
# PASS STATEMENT EXERCISES
# ============================================================================

# Objective: Understand the behavior of the pass statement.
# Task: What will be the output
# for i in range(5):
#     if i == 3:
#         pass  
#     print(i)

print("\nOutput of pass statement example:")
for i in range(5):
    if i == 3:
        pass  # Does nothing, execution continues
    print(i)
# Expected output: 0, 1, 2, 3, 4 (all numbers from 0 to 4)


# ============================================================================
# MATCH STATEMENT EXERCISES
# ============================================================================

# Objective: Determine if a day is a weekday or weekend using match statement.
# Task: Write a program that takes a day of the week as input and prints whether it's a weekday or weekend using match conditional statements.

day = input("\nEnter a day of the week (e.g., Monday, Tuesday, etc.): ").lower()

match day:
    case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
        print(f"{day.capitalize()} is a weekday.")
    case "saturday" | "sunday":
        print(f"{day.capitalize()} is a weekend.")
    case _:
        print(f"'{day}' is not a valid day of the week.")
