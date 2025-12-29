# Examples using map(), filter(), and reduce() functions

# 1. Using map() to double each element of a list
a = [1, 2, 3, 4]
doubled = list(map(lambda x: x * 2, a))
print("1. Doubled list:", doubled)
# Expected Output: [2, 4, 6, 8]

# 2. Using filter() and lambda to extract all even numbers from a list of integers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("2. Even numbers:", even_numbers)
# Expected Output: [2, 4, 6, 8, 10]

# 3. Using reduce() and lambda to find the longest word in a list of strings
from functools import reduce
words = ["apple", "banana", "cherry", "date"]
longest_word = reduce(lambda x, y: x if len(x) >= len(y) else y, words)
print("3. Longest word:", longest_word)
# Expected Output: 'banana'

# 4. Using map() to square each number in the list and round the result to one decimal place
my_floats = [4.35, 6.09, 3.25, 9.77, 2.16, 8.88, 4.59]
squared_rounded = list(map(lambda x: round(x ** 2, 1), my_floats))
print("4. Squared and rounded:", squared_rounded)
# Expected Output: [18.9, 37.1, 10.6, 95.5, 4.7, 78.9, 21.1]

# 5. Using filter() to select names with 7 or fewer characters from the list
my_names = ["olumide", "akinremi", "josiah", "temidayo", "omoseun"]
short_names = list(filter(lambda x: len(x) <= 7, my_names))
print("5. Names with 7 or fewer characters:", short_names)
# Expected Output: ['olumide', 'josiah', 'omoseun']

# 6. Using reduce() to calculate the sum of all numbers in a list
numbers_sum = [1, 2, 3, 4, 5]
sum_result = reduce(lambda x, y: x + y, numbers_sum)
print("6. Sum of numbers:", sum_result)
# Expected Output: 15

