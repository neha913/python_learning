# ============================================================================
# LIST AND DICTIONARY COMPREHENSIONS
# ============================================================================

# Objective: Given a list of numeric strings, convert them into integers using List Comprehensions.
# Task: Convert strings to integers using list comprehension.

strings = ["1", "2", "3", "4", "5"]
converted_integers = [int(s) for s in strings]

print("1. Convert Strings to Integers:")
print(f"Original strings: {strings}")
print(f"Converted integers: {converted_integers}")
print(f"Expected output: [1, 2, 3, 4, 5]")
print(f"Match: {converted_integers == [1, 2, 3, 4, 5]}")


# Objective: Extract all integers from a list that are greater than 10 using List Comprehensions.
# Task: Filter numbers greater than 10 using list comprehension.

numbers = [1, 5, 13, 4, 16, 7]
filtered_numbers = [n for n in numbers if n > 10]

print("\n2. Extract Integers Greater Than 10:")
print(f"Original numbers: {numbers}")
print(f"Numbers greater than 10: {filtered_numbers}")
print(f"Expected output: [13, 16]")
print(f"Match: {filtered_numbers == [13, 16]}")


# Objective: Create a list of squares for numbers from 1 to 5 using List Comprehensions.
# Task: Generate squares using list comprehension.

squares = [n ** 2 for n in range(1, 6)]

print("\n3. List of Squares from 1 to 5:")
print(f"Squares: {squares}")
print(f"Expected output: [1, 4, 9, 16, 25]")
print(f"Match: {squares == [1, 4, 9, 16, 25]}")


# Objective: Convert a 2D list into a 1D list using List Comprehensions.
# Task: Flatten a 2D matrix using list comprehension.

matrix = [[1, 3, 4], [23, 32, 56, 74], [-2, -6, -9]]
flattened_list = [item for sublist in matrix for item in sublist]

print("\n4. Flatten 2D List to 1D:")
print(f"Original matrix: {matrix}")
print(f"Flattened list: {flattened_list}")
print(f"Expected output: [1, 3, 4, 23, 32, 56, 74, -2, -6, -9]")
print(f"Match: {flattened_list == [1, 3, 4, 23, 32, 56, 74, -2, -6, -9]}")


# Objective: Given two lists, create a dictionary using dictionary comprehension.
# Task: Create dictionary from keys and values lists using dictionary comprehension.

keys = ['a', 'b', 'c']
values = [1, 2, 3]
result_dict = {k: v for k, v in zip(keys, values)}

print("\n5. Create Dictionary from Two Lists:")
print(f"Keys: {keys}")
print(f"Values: {values}")
print(f"Result dictionary: {result_dict}")
print(f"Expected output: {{'a': 1, 'b': 2, 'c': 3}}")
print(f"Match: {result_dict == {'a': 1, 'b': 2, 'c': 3}}")


# Objective: Given a dictionary, create a new dictionary containing only entries with values above 80.
# Task: Filter dictionary using dictionary comprehension.

scores = {'Alice': 85, 'Bob': 70, 'Charlie': 90}
high_scores = {name: score for name, score in scores.items() if score > 80}

print("\n6. Filter Dictionary - Scores Above 80:")
print(f"Original scores: {scores}")
print(f"Scores above 80: {high_scores}")
print(f"Expected output: {{'Alice': 85, 'Charlie': 90}}")
print(f"Match: {high_scores == {'Alice': 85, 'Charlie': 90}}")
