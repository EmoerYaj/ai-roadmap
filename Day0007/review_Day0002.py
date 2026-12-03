### Review and Refresher on Day 0002
## Data Types, Operators, and If Statements

### Data Types ###
# type function - identify what type of variable is a variable

# Supposed you have str,int,float and bool but you don't know it
name = "Ed" 
age = 22
height = 1.72
is_student = False
# You simply use "type" function to identify it
print(type(name))
print(type(age))
print(type(height))
print(type(is_student))


###Operators###
#Arithmethic Operators namely: {+} {-} {*} {/} {%} {//} {**}
print("Arithmatic Operators")
print(150 + 10) # Addition
print(150 - 10) # Subtraction
print(150 * 10) # Multiplication
print(100 / 9) # Division that returns a float (whole number + remainder)
print(100 // 9) # Floor division (whole number w/o thee remainder)
print(100 % 9) # Modulus (gives you the remainder after division)
print(100 ** 2) # Exponent (Multiply by itself how many times)

### Comparison ###
# {==} {!=} {>} {<} {>=} {<=}
# Comparison returns a boolean 'true or false'

print("\nComparison\n")
print(100 == 100) # is Equal to
print(100 != 100) # not equal to
print(1000 > 100) # greater than
print(101 < 100) # less than
print(23 >= 100) # greater than or equal to
print(43 <= 100) # less than or equal to

### Logical ###
#{and} {or} {not}
# returns a boolean 'true or false'
# Use with comparisson function

value1 = 101
value2 = 175
print("\nLogical\n")
print(value1 >= value2 and value1 == value2) # both needs to be true in order to return 'true'
print(value1 <= value2 or value1 == value2) # only one needs to be correct to return 'true'
print(not value1 == value2) # if it is wrong return 'false'
# NOTE: the "not" in this case says is "value1 and value 2 is not equal"
#       it could also be done as "value1 != value2"

### If statements ###

# IF STATEMENT  namely : {if} {elif} {else}
# to use if statement we need to use comparisson and/or logical
# basic use is 2 statements comparing each other if it's true the code runs the insed of that statements if not it ignores what's inside the statements
print("\nIF Statements \n")
speed = 80

if speed > 100:
    print("Too Fast")
if speed == 100:                     # you could use if on all if statement
    print("Maximum Speed Limit")
elif speed > 60:                     # but elif is much readable
    print("Normal Speed")
elif speed == 60:
    print("Minimum Speed Limit")
else:
    print("Below the Speed Limit")