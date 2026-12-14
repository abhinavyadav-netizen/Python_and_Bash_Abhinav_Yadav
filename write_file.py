# Task 3: Write to a File
# Creates a text file and writes content to it using open() and write().

file_name = "sample.txt"

file = open(file_name, "w")          # "w" = write mode (creates the file)
file.write("Hello! This file was created using Python.\n")
file.write("Python makes file handling easy.\n")
file.write("open() opens the file and write() adds text to it.\n")
file.write("Always close the file after writing.\n")
file.close()

print(f"Content written to '{file_name}' successfully.")
