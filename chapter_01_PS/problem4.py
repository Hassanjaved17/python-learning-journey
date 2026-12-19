# Write a python program to print the contents of a directory using the os module. Search
# online for the function which does that.


import os


# specify the path of the directory you want to print
directory_path = "D:/Python_Course/chapter_01_PS"

#List all files and directories in the specified path
content = os.listdir(directory_path)

# print the contents of the directory
print("Contents of the directory:")
for item in content:
    print(item)
    
