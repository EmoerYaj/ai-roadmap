### MODULE
## Module is simply a Python file that contains code you can reuse in another file/code.
# This is the file we will be using to store codes

# We will be using this file as tha main code/file.

# First we need to call or say this is the file we will be getting the other codes
# The file could be call using 'import' function

import math_utils # By doing this we add all the function inside that file


# Now try calling that functions we define
# we use file-name.function-name in this case math_utils.add(or any other function we define)
print(math_utils.add(100, 10)) # Addition
print(math_utils.sub(100, 10)) # Subtraction
print(math_utils.multiply(100, 10)) # Multiplication
print(math_utils.div(100, 9)) # Division that returns a float
print(math_utils.modulo(100, 9)) # Modulus (gives you the remainder after division)
print(math_utils.floor_div(100, 9)) # Floor division (whole number quotient)
print(math_utils.exponent(100, 2)) # Exponent (Multiply by itself how many times)


# But what if we only one specific function we define?
# We could use 'from module import function'

from temp_functions import greet # Now we can use that ceratin function only from other files

# Now using that function
greet("Howard")


# We could also re-name or use an alias of an function from another file
# import module as alias

from temp_functions import goodbye as gbye
# We could also do 'import temp_functions as tfunctions' if you want the whole file to be alias as well.

# Now to use that function
gbye("Amy")
