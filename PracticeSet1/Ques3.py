# Program to print the contents of a directory using the os module

import os

directory_path = "D:\ClaudeCode"

contents = os.listdir(directory_path)

for item in contents:
    print(item)
