# Datetime and File Operations Examples

from datetime import datetime, timedelta
import os

print("=" * 70)
print("1. Add a week and 12 hours to a date")
print("=" * 70)
# Given date: March 22, 2020, at 10:00 AM
original_date = datetime(2020, 3, 22, 10, 0, 0)
print(f"Original date time: {original_date}")

# Add a week (7 days) and 12 hours
new_date = original_date + timedelta(days=7, hours=12)
print(f"New date time: {new_date}")

print("\n" + "=" * 70)
print("2. Get dates of yesterday, today, and tomorrow")
print("=" * 70)
today = datetime.now()
yesterday = today - timedelta(days=1)
tomorrow = today + timedelta(days=1)

print(f"Yesterday: {yesterday.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Today: {today.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Tomorrow: {tomorrow.strftime('%Y-%m-%d %H:%M:%S')}")

print("\n" + "=" * 70)
print("3. OS module operations - CWD, create folder, list files, remove folder")
print("=" * 70)
# Get current working directory
current_dir = os.getcwd()
print(f"Current working directory: {current_dir}")

# Create a folder "test"
test_folder = os.path.join(current_dir, "test")
if not os.path.exists(test_folder):
    os.makedirs(test_folder)
    print(f"Created folder: {test_folder}")
else:
    print(f"Folder already exists: {test_folder}")

# List all files and folders in the current working directory
print("\nFiles and folders in current directory:")
for item in os.listdir(current_dir):
    item_path = os.path.join(current_dir, item)
    if os.path.isdir(item_path):
        print(f"  [DIR]  {item}")
    else:
        print(f"  [FILE] {item}")

# Remove the directory "test"
if os.path.exists(test_folder):
    os.rmdir(test_folder)
    print(f"\nRemoved directory: {test_folder}")

print("\n" + "=" * 70)
print("4. Rename a file from old_name.txt to new_name.txt")
print("=" * 70)
# Create old_name.txt for demonstration
old_filename = "old_name.txt"
new_filename = "new_name.txt"

# Create a test file
with open(old_filename, 'w') as f:
    f.write("This is a test file for renaming demonstration.")

if os.path.exists(old_filename):
    os.rename(old_filename, new_filename)
    print(f"File renamed from '{old_filename}' to '{new_filename}'")
    
    # Clean up - rename back for demonstration purposes
    # (In real scenario, you might want to keep the new name)
    if os.path.exists(new_filename):
        os.rename(new_filename, old_filename)
        print(f"Renamed back to '{old_filename}' for cleanup")
        os.remove(old_filename)
        print(f"Removed '{old_filename}'")

print("\n" + "=" * 70)
print("5. Get the size of a file named example.txt")
print("=" * 70)
# Create example.txt file
example_filename = "example.txt"
with open(example_filename, 'w') as f:
    f.write("This is an example file for size demonstration.\n")
    f.write("It contains multiple lines of text.")

if os.path.exists(example_filename):
    file_size = os.path.getsize(example_filename)
    print(f"File: {example_filename}")
    print(f"Size: {file_size} bytes")
    
    # Clean up
    os.remove(example_filename)
    print(f"Removed '{example_filename}'")

print("\n" + "=" * 70)
print("6. Convert string 'Feb 25 2020 4:20PM' into a Python datetime object")
print("=" * 70)
date_string = "Feb 25 2020 4:20PM"
# Parse the string into datetime object
date_obj = datetime.strptime(date_string, "%b %d %Y %I:%M%p")
print(f"Input string: {date_string}")
print(f"Output: {date_obj}")

print("\n" + "=" * 70)
print("7. Subtract 7 days from the date 2025-02-25")
print("=" * 70)
given_date = datetime(2025, 2, 25)
new_date = given_date - timedelta(days=7)
print(f"Given date: {given_date.strftime('%Y-%m-%d')}")
print(f"New date: {new_date.strftime('%Y-%m-%d')}")

print("\n" + "=" * 70)
print("8. Format the date 2020-02-25 as 'Tuesday 25 February 2020'")
print("=" * 70)
date_to_format = datetime(2020, 2, 25)
formatted_date = date_to_format.strftime("%A %d %B %Y")
print(f"Original date: {date_to_format.strftime('%Y-%m-%d')}")
print(f"Formatted date: {formatted_date}")

print("\n" + "=" * 70)
print("All examples completed!")
print("=" * 70)
