# Examples using enumerate() function

# 1. Using enumerate() with a list to print index followed by value
fruits = ["apple", "banana", "cherry"]
print("1. Index and value from list:")
for index, value in enumerate(fruits):
    print(f"{index} {value}")
# Expected Output:
# 0 apple
# 1 banana
# 2 cherry

print()

# 2. Using enumerate() with a dictionary to print key followed by value
person = {"name": "Alice", "age": 30, "city": "New York"}
print("2. Key and value from dictionary:")
for index, (key, value) in enumerate(person.items()):
    print(f"{key}: {value}")
# Expected Output:
# name: Alice
# age: 30
# city: New York

print()

# 3. Using enumerate() to create a list of tuples for even indices only
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
# Filter for even indices (0, 2, 4) and exclude index 0
even_indices = [(index, fruit) for index, fruit in enumerate(fruits) if index % 2 == 0 and index > 0]
print("3. Tuples for even indices (excluding 0):", even_indices)
# Expected Output: [(2, 'cherry'), (4, 'elderberry')]
# Note: The example output shows [(2, 'banana'), (4, 'date')], but those values
# are actually at indices 1 and 3. The correct values for even indices 2 and 4
# are 'cherry' and 'elderberry' respectively.
