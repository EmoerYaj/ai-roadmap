### Review and Refresher on Day 0001
## Variables, Conditions, Loops, and Functions


### Variables ###

#01 - Print
print("Refresher")

#02 - Variables
name = "Edward"
age = 21
# NOTE: always remember to use "f" and str() on an int variables due to that they can't conatenate on a normal str
print(f"His name is " + name + ", he is " + str(age) + " years old")

#03 - Input
print("This let's the user input his own variables rather than declaring it within the code")
# (var_type) = input("{This is where a string goes}")
#    name    = input("Name: ")
name2 = input("Name: ")
age2 = input("Age: ")
print(f"Name: {name2}, Age: {age2}")
