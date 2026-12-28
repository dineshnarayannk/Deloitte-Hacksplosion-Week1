# Deloitte Hacksplosion 2026
# Week 1 - Directory Listing Practice

import os

print("=" * 45)
print("DELOITTE HACKSPLOSION 2026")
print("DIRECTORY LISTING PRACTICE")
print("=" * 45)

# 1. Display current working directory
print("\n1. CURRENT WORKING DIRECTORY")

current_directory = os.getcwd()
print(current_directory)

# 2. Display all files and folders
print("\n2. FILES AND FOLDERS")

items = os.listdir(current_directory)

for item in items:
    if os.path.isdir(item):
        print("[FOLDER]", item)
    else:
        print("[FILE]", item)

# 3. Create a new directory
print("\n3. DIRECTORY CREATION")

folder_name = "test_directory"

os.makedirs(folder_name, exist_ok=True)

print("Directory created:", folder_name)

# 4. Verify directory existence
print("\n4. DIRECTORY VERIFICATION")

if os.path.exists(folder_name):
    print("Directory exists successfully.")
else:
    print("Directory creation failed.")

# 5. Display updated directory contents
print("\n5. UPDATED DIRECTORY CONTENTS")

for item in os.listdir(current_directory):
    print(item)

print("\nDirectory listing practice completed.")