# Task: Convert the following values to the specified types and print the results

# Convert 3.75 to an integer and print the value
value1 = 3.75
int_value = int(value1)
print(f"{int_value}")

# Convert "123" to a float and print the value
value2 = "123"
float_value = float(value2)
print(f'{float_value}')

# Convert 0 to a boolean and print the value
value3 = 0
bool_value = bool(value3)
print(f"{bool_value}")

# Convert False to a string and print the value
value4 = False
str_value = str(value4)
print(f"{str_value}")

# Convert all characters in the string to uppercase
x = "hello"
uppercase_x = x.upper()
print(f"{uppercase_x}")

# Given x = 5 and y = 3.14, calculate z = x + y and determine the data type of z. And convert it to integer.
x = 5
y = 3.14
z = x + y
z_type = type(z)
z_int = int(z)
print(f"{z_int}")

# Given the string s = 'hello', perform the following operations:
s = 'hello'

# Convert the string to uppercase
s_uppercase = s.upper()
print(f"{s_uppercase}")

# Replace 'e' with 'a'
s_replaced = s.replace('e', 'a')
print(f"{s_replaced}")

# Check if the string starts with 'he'
starts_with_he = s.startswith('he')
print(f"{starts_with_he}")

# Check if the string ends with 'lo'
ends_with_lo = s.endswith('lo')
print(f"{ends_with_lo}")
