import os

try:
    with open("My_File.txt", "r") as file:
        content = file.read()
        words = content.split()
        print("Words in the file:", words)
except FileNotFoundError:
    print("The file 'My_File.txt' does not exist.")

if os.path.exists("My_File.txt"):
    print("The file 'My_File.txt' exists.")
else:
    print("The file 'My_File.txt' does not exist.")

if not os.path.exists("My_File.txt"):
    with open("My_File.txt", "w") as file:
        file.write("This is a sample content for My_File.txt")
    print("Created the file 'My_File.txt'.")
else:
    print("The file 'My_File.txt' already exists, not creating a new one.")

if os.path.exists("sample_doc.txt"):
    os.remove("sample_doc.txt")
    print("Deleted the file 'sample_doc.txt'.")
else:
    print("The file 'sample_doc.txt' does not exist.")
