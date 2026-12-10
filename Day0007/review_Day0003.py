### Review and Refresher on Day 0003
## List, Loops and Functions


### List ###
# List is a variable that holds multiple values

# The value has their own assign code/key starting from the left [0,1,2,3....]
this_is_a_list = ["Value1","Value2","Value3"]
print(this_is_a_list) # prints all the value inside the list
print(this_is_a_list[2]) #prints the 3rd value


### Loops ###
# this repeats the code again and again as long as the paramter returns true.

# For Loop
# for must used the "in" to expect how many times the loop will repeat
# in "range(n)" the 'n' could be substitute on how may times the loop would do
for i in range(5):
    print(f"This is Loop number {i+1}")

# for loops could also be used with list
# the variable "the_list" holds the values inside of "this_is_a_list" one by one until all is been used
for the_list in this_is_a_list:
    print(the_list)

# While Loop
# The while loop repeats in loop as long as the parameter remains "true"
# There 2 major way to use a while loop

# 1 is that it needs a varible 
count = 1
while count <= 5:
    print(f"This is the current number of loop: {count}")
    count+=1 # this part is needed due to that count will always be one and the parameter will always be true, making it loop again and again.

# 2 using a boolean(true,false) and using "break" to get out of while loop
num = 1
while True:
    if num <= 3:
        print(f"The statement is still true for {num} times")
        num += 1
    else:
        break

# Functions #
# A functions lets you use a code without it being used until it is called
# we first declare it and call it when it's time to use it

def function(string):
    print(f"This is function and the message is {string}")

function("Summon")
function("Called")


def calculus(a, b):
    return a+b

result = calculus(2,3)
print(result)