### FUNCTIONS
# Functions let ypu reuse a code or call it
# We could do this using 'def' function

#Example 1
#We first define what should this code do and what value it accept
def greet(name):
    print(f"Hello {name}, this is how you use 'def'")

# Now we use the def by using its name and the parameters to enter
greet("John")
greet("Abby")
greet("Ronald")

## Now lets use parameters 'return'
def add(a,b):
    return a + b

result = add(4, 5)
print(result)