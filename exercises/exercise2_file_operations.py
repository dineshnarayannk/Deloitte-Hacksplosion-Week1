# File Handling Practice

import os

folder_name = "practice_files"
file_name = "sample.txt"

# Create a folder
os.makedirs(folder_name, exist_ok=True)

# Create and write to a file
file_path = os.path.join(folder_name, file_name)

with open(file_path, "w") as file:
    file.write("Deloitte Hacksplosion 2026\n")
    file.write("Week 1 - File Handling Practice\n")
    file.write("Learning file operations using Python.")

print("File created successfully.")

# Read the file
with open(file_path, "r") as file:
    content = file.read()

print("\nFile Content:")
print(content)

# Display file information
print("\nFile Exists:", os.path.exists(file_path))
print("File Size:", os.path.getsize(file_path), "bytes")