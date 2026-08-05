### LIST
#List let list a number of item using only one variable
# Listname = ["Val1", "Val2", "Val3", "...", ...]

#Instantiate a list

animals = ["bird", "cat", "dog", "eel", "fox", "limur"]

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

#calling all the values inside a list
print(animals)

#Calling values one at a time inside a list.
#Indexing, the number starts with 0 not 1
print(animals[0])
print(animals[5])
print(animals[3])

## Len() functions tell ypu how long is the length of the list.
print(len(animals))

#negative indexing
#this type of indexing lets you call the value starting from the end to start and it starts with "-1".
print(animals[-1])
print(animals[-2])