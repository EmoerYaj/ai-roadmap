## DATA TYPES


## Review

#Initialize variable
name = "Rome"
age = 22
height = 1.72
is_student = False

#Test Print
print(name)
print(age)
print(height)
print(is_student)


## type returns what kind of variable has been declared
print(type(name))
print(type(age))
print(type(height))
print(type(is_student))


#Print out in a structural sentence

#Option 1: In order to print strings and int numbers is to convert it first to string using 'str(int)'
print("My name is " + name + ", " + str(age) + "years old. With a height of " + str(height) + " meters. \n" + "I'm I a student? : " + str(is_student))

#Option 2: f-string
# In order to make the process easier rather than converting evrything to str, w will b using '{}'
print(f"My name is {name}, I am {age} years old. With a height of {height} meters.\nI'm I a student? : {is_student}")

#When you also want to show what type a variable in a structural sentnce we also have 2 options

#Option 1: Convert to str(type(var))
print(name + " is a " + str(type(name)))

#Option 2: f-string
print(f"{name} is a {type(name)}")