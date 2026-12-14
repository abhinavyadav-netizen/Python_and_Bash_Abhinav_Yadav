# Task 4: Read from a File
# Opens the file in read mode and uses file.read() to display its content.

file_name = "sample.txt"

try:
    file = open(file_name, "r")      # "r" = read mode
    content = file.read()            # read the whole file as one string
    file.close()

    print(f"Content of '{file_name}':")
    print("-" * 40)
    print(content, end="")
    print("-" * 40)
except FileNotFoundError:
    print(f"'{file_name}' not found. Run write_file.py first.")
