### Dictionary
# Dictionary stores value in a pair, Their variable and value


student = {
    "name": "Roland",
    "age": 22,
    "occupation": "Unemployed"
}

#We could call the values inside the Dictionary using this code
# dictionary_name["variable_name"]
# Now to print that output

print(student["name"])
print(f"Age {student["age"]} years old")
print(student["occupation"])

# We can also change the values inside the variables

student["age"] = 23

print(student["age"])

# We can also delete the variables and its value
# we are to use del function to delete

del student["occupation"]
print(student) # the occupation and its value should now be remove

# We could also insert new variable and value pair inside an existing dictionary

student["school"] = "PUP"
print(student)

# We could also know the length of the dictionary

print(len(student))

# We could also use dict() function to make and rewrite a empty or existing dictionary

student = dict(country = "PH")
emptydictionary = dict()
print(student)
print(emptydictionary)

# We could also have list, boolean on a dictionary, even a dictionary inside a dictionary is possible

variables_type = {
    "String": "This is a String",
    "Int": 23,
    "Float": 21.16,
    "List": ["Value1", "Value2", "Value3"],
    "Dictionary_in_dictionary":  {
        "Diction1" : "Diction1Value",
        "Diction2" : "Diction2Value"
    }
}
print(variables_type)

# We could also call a specific value inside the list of the dictionary
print(variables_type["List"][1])

# Printing the dictionray inside the dictionary
print(variables_type["Dictionary_in_dictionary"]["Diction1"])


