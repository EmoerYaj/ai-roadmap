### Strings Method
# Using certain function we could modify a string

# Example

name = " jAson nUdGe fInaL "

# Make them all capitalize
print(name.upper())

# Make them all lower case
print(name.lower())

# Makes the first letter of every word capitalize
print(name.title())

# Replace function replace the specified word into something new
# Note: IT'S CASE SENSETIVE
name = name.replace("fInaL", "Last")
print(name)

# Strip removes spaces
name = name.strip()
print(name)

# Len gives back how many charcters it have, including spaces
print(len(name))

# Split converts all string into a list
print(name.split())