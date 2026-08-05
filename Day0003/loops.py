### LOOPS AND WHILE
# Loops let's you loop ovr and over again as long as the conditions are met
# While let's you loop a code until it the condition becomes false

# Loops
# i automatically has a value of 0
# rang refers to how many loops do you want to happen
print("\nFor Loops Below\n")

for i in range(3):
    print(f"Hello x{i+1}")


## Using loops to go through list
animals = ["bird", "cat", "dog", "eel", "fox", "limur"]

# the variable 'animal' has became the place holder of the value of the list animals
for animal in animals:
    print(animal)

# Loops using range
# in 'range' we can specify how many loops we want, and will stop after a certain range

for number in range(5):
    print(number)


## While
# while loop repeats until a condition becomes False.
# In this scenario we need to define a variable first before using while
print("\nWhile Loops Below\n")

count = 1
while count <=5:
    print(count)
    count += 1 # if we remove this line, it will pnly print indefinetly because the condition will always to be true


# Print the list 'animals' using while

ani = 0
while ani < len(animals):
    print(animals[ani])
    #print(ani)
    ani += 1

# We could also use if-else why using While
# We could also do to print what numbers are Odd numbers
j = 0

while j <= 6:
    if j % 2 == 1:
        print(f"{j} is an Odd number")
    else:
        print(j)
    j+=1

