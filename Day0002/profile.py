## INPUT FUNCTION
# Ask the usr to input the data rather than deeclaring the variables


print("Input the reequired data.")
# By putting 'input' we could ask the user to type the data he wanted
name = input("Enter your name: ")
age = input("Enter your age: ")
job = input("Enter your occupation: ")

print(f"Your name is {name}, {age} years old. Your current Occupation is {job}")

# But in the code above all input variable is 'str'
# We could check it by using datatypes
print(type(name))
print(type(age))
print(type(job))

# if we want to change that we could modify th code
#Type Conversion

dog_name = str(input("Enter your dog's name: "))
dog_age = int(input("Enter your dog's age: "))
dog_weight = float(input("Enter your dog's weight in kg: "))

# Now we could check it using datatypes

print(f"{type(dog_age)}, {type(dog_name)}, {type(dog_weight)}") 
# Expected Output : <class 'int'>, <class 'str'>, <class 'float'>
