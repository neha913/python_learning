# Examples for finding Maximum and Minimum Values

# 1. Find the Maximum and Minimum Values in a List
# Given a set of numbers, find the maximum and minimum values.
numbers = [1, 32, 63, 14, 5, 26, 79, 8, 59, 10]
max_value = max(numbers)
min_value = min(numbers)
print("1. Maximum value in list:", max_value)
print("   Minimum value in list:", min_value)
# Expected Output: Maximum value in list: 79
#                  Minimum value in list: 1

# 2. Find the Maximum and Minimum Values in a Set
# Given a set of numbers, find the maximum and minimum values.
setn = {5, 10, 3, 15, 2, 20}
max_set = max(setn)
min_set = min(setn)
print("2. Maximum value in set:", max_set)
print("   Minimum value in set:", min_set)
# Expected Output: Maximum value in set: 20
#                  Minimum value in set: 2

# 3. Find Shortest and Longest Word in a List
# Write a Python function that takes a list of strings as input and returns 
# a tuple containing the shortest and longest word from the list, in that order.
# If there are multiple words of the same shortest or longest length, 
# return the first shortest/longest word found.
def find_shortest_longest(words):
    """
    Returns a tuple containing the shortest and longest word from the list.
    If there are multiple words of the same length, returns the first one found.
    """
    if not words:
        return None
    
    shortest = min(words, key=len)
    longest = max(words, key=len)
    return (shortest, longest)

words = ["apple", "banana", "kiwi", "grapefruit", "orange"]
result = find_shortest_longest(words)
print("3. Shortest and longest words:", result)
# Expected Output: ('kiwi', 'grapefruit')
