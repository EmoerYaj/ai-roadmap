### FILE HANDLING
# with open function lets you open a file and withat open file you could
#
# "r" → Read
# "w" → Write (overwrites)
# "a" → Append (adds to the end)


# If there is no file exist it would create one for itself
# Specifying where to put the file should also be practice

# w lets you write
with open("Day0004/scratch.txt", "w") as file:
    file.write("Hello")

# r lets you read it
with open("Day0004/scratch.txt", "r") as file:
    print(file.read())

with open("Day0004/scratch.txt", "a") as file:
    file.write("\nThis is a new line and text")

with open("Day0004/scratch.txt", "r") as file:
    print(file.read())


# If you try to use "w" again it wil replace all the text on the files
# Of what you would like to write on it
with open("Day0004/scratch.txt", "w") as file:
    file.write("Will be Replaced")

with open("Day0004/scratch.txt", "r") as file:
    print(file.read())
