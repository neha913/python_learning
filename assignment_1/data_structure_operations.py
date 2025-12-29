# Objective: Find and print the maximum and minimum values from a list.
# Task: Given a list of numbers, find and print the maximum and minimum values.

nums = [1, 2, 3, 4, 5]
max_value = max(nums)
min_value = min(nums)
print(f"List: {nums}")
print(f"Maximum value: {max_value}")
print(f"Minimum value: {min_value}")


# Objective: Merge two lists into one.
# Task: Given two lists, merge the values from both lists to one and print.

a = [1, 2, 3, 4]
b = [5, 6, 7, 8]
merged_list = a + b
print(f"\nList a: {a}")
print(f"List b: {b}")
print(f"Merged list: {merged_list}")


# Objective: Count occurrences of a specific value in a list.
# Task: From a list, print the number of times the value 3 appears in the list.

a = [1, 3, 4, 5, 2, 1, 3, 9, 3]
count_3 = a.count(3)
print(f"\nList: {a}")
print(f"Number of times 3 appears: {count_3}")


# Objective: Sort a list and print it.
# Task: From below list, Sort the list and print.

a = [1, 3, 4, 5, 2, 1, 3, 9, 3]
sorted_list = sorted(a)
print(f"\nOriginal list: {a}")
print(f"Sorted list: {sorted_list}")


# Objective: Add an element to a set.
# Task: Given a set, add the element 6 to it and print the updated set.

numbers = {1, 2, 3, 4, 5}
print(f"\nOriginal set: {numbers}")
numbers.add(6)
print(f"Updated set after adding 6: {numbers}")


# Objective: Remove an element from a set.
# Task: Given a set, remove the element 3 from it and print the updated set.

numbers = {1, 2, 3, 4, 5}
print(f"\nOriginal set: {numbers}")
numbers.remove(3)
print(f"Updated set after removing 3: {numbers}")


# Objective: Find the intersection of two sets.
# Task: Given two sets, find and print their intersection.

set1 = {1, 2, 3}
set2 = {3, 4, 5}
intersection = set1.intersection(set2)
print(f"\nSet 1: {set1}")
print(f"Set 2: {set2}")
print(f"Intersection: {intersection}")


# Objective: Count occurrences of an element in a tuple.
# Task: Given a tuple, count and print the number of occurrences of the element 'apple'.

fruits = ('apple', 'banana', 'apple', 'cherry')
count_apple = fruits.count('apple')
print(f"\nTuple: {fruits}")
print(f"Number of times 'apple' appears: {count_apple}")


# Objective: Concatenate two tuples.
# Task: Given two tuples, concatenate them and print the result.

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
concatenated_tuple = tuple1 + tuple2
print(f"\nTuple 1: {tuple1}")
print(f"Tuple 2: {tuple2}")
print(f"Concatenated tuple: {concatenated_tuple}")


# Objective: Access a dictionary value by key.
# Task: Access and print the value associated with the key "age" from the dictionary.

person = {"name": "Alice", "age": 30, "city": "New York"}
age_value = person["age"]
print(f"\nDictionary: {person}")
print(f"Value for key 'age': {age_value}")


# Objective: Add a new key-value pair to a dictionary.
# Task: Add new key, gender to dictionary and assign "M" to it and print.

person = {"name": "Alice", "age": 30, "city": "New York"}
print(f"\nOriginal dictionary: {person}")
person["gender"] = "M"
print(f"Updated dictionary after adding 'gender': {person}")


# Objective: Remove a key from a dictionary.
# Task: Remove the key "city" from the above Dict and print.

person = {"name": "Alice", "age": 30, "city": "New York", "gender": "M"}
print(f"\nDictionary before removal: {person}")
del person["city"]
print(f"Dictionary after removing 'city': {person}")


# Objective: Merge two dictionaries into one.
# Task: Given two dictionaries, merge them into one.

dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged_dict = {**dict1, **dict2}
print(f"\nDictionary 1: {dict1}")
print(f"Dictionary 2: {dict2}")
print(f"Merged dictionary: {merged_dict}")
