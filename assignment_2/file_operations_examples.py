# File Operations Examples

# 1. Read entire content of a file
def read_file_content(filename):
    """
    Reads the entire content of a file and displays it.
    
    Args:
        filename: Name of the file to read (e.g., 'sample.txt')
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")


# 2. Count words in a file
def count_words(filename):
    """
    Counts the number of words in a file.
    
    Args:
        filename: Name of the file to read (e.g., 'words.txt')
    
    Returns:
        Number of words in the file
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            words = content.split()
            word_count = len(words)
            print(f"Number of words in '{filename}': {word_count}")
            return word_count
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return 0
    except Exception as e:
        print(f"Error reading file: {e}")
        return 0


# 3. Write string to a file
def write_to_file(filename, content):
    """
    Writes a string to a file.
    
    Args:
        filename: Name of the file to write to (e.g., 'output.txt')
        content: String content to write to the file
    """
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"Successfully wrote content to '{filename}'")
    except Exception as e:
        print(f"Error writing to file: {e}")


# 4. Create CSV file with student data
def create_students_csv(filename):
    """
    Creates a CSV file with student data (Name, Roll Number, Marks).
    
    Args:
        filename: Name of the CSV file to create (e.g., 'students.csv')
    """
    import csv
    
    data = [
        ["Name", "Roll Number", "Marks"],
        ["Alice", "101", "85"],
        ["Bob", "102", "90"],
        ["Charlie", "103", "88"]
    ]
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerows(data)
        print(f"Successfully created CSV file '{filename}' with {len(data)-1} student entries")
    except Exception as e:
        print(f"Error creating CSV file: {e}")


# 5. Generator to fetch all data from a file
def file_line_generator(filename):
    """
    Generator function that yields each line from a file.
    This is memory-efficient for large files as it reads one line at a time.
    
    Args:
        filename: Name of the file to read
    
    Yields:
        Each line from the file (as a string)
    """
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                yield line.rstrip('\n')  # Remove trailing newline
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as e:
        print(f"Error reading file: {e}")


# Example Usage and Testing

if __name__ == "__main__":
    print("=" * 50)
    print("1. Read entire content of sample.txt:")
    print("=" * 50)
    read_file_content("sample.txt")
    
    print("\n" + "=" * 50)
    print("2. Count words in words.txt:")
    print("=" * 50)
    count_words("words.txt")
    
    print("\n" + "=" * 50)
    print("3. Write 'Hello, Python!' to output.txt:")
    print("=" * 50)
    write_to_file("output.txt", "Hello, Python!")
    
    print("\n" + "=" * 50)
    print("4. Create students.csv file:")
    print("=" * 50)
    create_students_csv("students.csv")
    
    print("\n" + "=" * 50)
    print("5. Generator to fetch all data from a file:")
    print("=" * 50)
    print("Reading lines from a file using generator (first 10 lines shown):")
    line_gen = file_line_generator("sample.txt")
    for i, line in enumerate(line_gen):
        if i < 10:  # Show first 10 lines
            print(f"Line {i+1}: {line}")
        else:
            break
    
    # To read all lines from a file with 100+ lines:
    print("\nReading all lines from a file (if it exists):")
    all_lines = list(file_line_generator("sample.txt"))
    print(f"Total lines read: {len(all_lines)}")
