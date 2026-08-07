### Exception Handling
# This function make sure that when a user input something it must be the right value
# This function uses this keywords
# - try:
# - except     | lets you handle the error.
# - else       | lets you execute code when there is no error.
# - finally    | lets you execute code, regardless of the result of the try- and except blocks.


# Example
try:
    age = int(input("Age: "))
except ValueError:
    print("Please enter a valid number")

# The code will not accept the input, and continue to other line of codes
# So if you want to make sure the variables has a value and correct
# You need to ask the user again and again until the value is correct

while True:
    try:
        height = int(input("Height (cm): "))
    except ValueError:
        print("Please Enter a valid number")
    else:
        break
    finally:
        print("I don't know if the unput are right or wrong, i just print after evrything")
