### OPERATORS

## Arithmatic
# {+} {-} {*} {/} {%} {//} {**}

# Using all arithmatic function
print("Arithmatic\n")
print(100 + 10) # Addition
print(100 - 10) # Subtraction
print(100 * 10) # Multiplication
print(100 / 9) # Division that returns a float
print(100 % 9) # Modulus (gives you the remainder after division)
print(100 // 9) # Floor division (whole number quotient)
print(100 ** 2) # Exponent (Multiply by itself how many times)


## Comparison
# {==} {!=} {>} {<} {>=} {<=}
# Comparison returns a boolean 'true or false'

print("\nComparison\n")
print(100 == 100) # is Equal to
print(100 != 100) # not equal to
print(50 > 100) # greater than
print(99 < 100) # less than
print(34 >= 100) # greater than or equal to
print(21 <= 100) # less than or equal to

## Logical
#{and} {or} {not}
# returns a boolean 'true or false'
# Use with comparisson

val1 = 20
val2 = 100

print("\nLogical\n")
print(val1 >= val2 and val1 == val2) # both needs to be true in order to return 'true'
print(val1 <= val2 or val1 == val2) # only one needs to be correct to return 'true'
print(not val1 == val2) # if it is wrong return 'false'
