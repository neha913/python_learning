# Objective: Ask the user for their name and greet them.
# Task: Write a program that asks the user for their name and then prints a greeting message using their name.

name = input("Please enter your name: ")
print(f"Hello, {name}! Nice to meet you.")


# Objective: Perform basic arithmetic operations based on user input.
# Task: Ask the user to enter two numbers from the user and print their sum, multiplication, and division.

num1 = float(input("\nEnter the first number: "))
num2 = float(input("Enter the second number: "))

sum_result = num1 + num2
multiplication_result = num1 * num2
division_result = num1 / num2

print(f"\nSum: {num1} + {num2} = {sum_result}")
print(f"Multiplication: {num1} * {num2} = {multiplication_result}")
print(f"Division: {num1} / {num2} = {division_result}")


# Task: Ask the user to enter input names separated by commas, split the string from comma and copy to a list and print.

names_input = input("\nEnter names separated by commas: ")
names_list = [name.strip() for name in names_input.split(',')]
print(f"List of names: {names_list}")


# Task: Ask the user to enter their age and check if they are eligible to vote based on their age.

age = int(input("\nEnter your age: "))
if age >= 18:
    print(f"You are {age} years old. You are eligible to vote.")
else:
    print(f"You are {age} years old. You are not eligible to vote. You need to be at least 18 years old.")


# For value = 3.14159, Using f-string print output for only up to 2 decimal places.
# Output: 3.14

value = 3.14159
print(f"\nValue formatted to 2 decimal places: {value:.2f}")
