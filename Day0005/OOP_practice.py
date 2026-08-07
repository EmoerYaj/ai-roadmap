### Object Oriented Programming
## Provides a clear structure to programs
## Makes code easier to maintain, reuse, and debug
## Allows you to build reusable applications with less code

# In OOP we use two different distinct functions
# 'Class' & 'Object'

# CLASS & OBJECT
# What's the difference?
# Imagine a cookie molder, and the cookies to mold using cookie molder
# Class is the cookie molder
# Object are the cookies that that have been molded.


# Now a class is like a template
# If you are trying to get the info of 100 people, you dont want to manually incode it.
# So we are gonna use class


# But remember there are lot of things to use:
# - class
# - __init__
# - self
# - method

# Example of a class

class Player:
    def __init__(self, name, age):   # __init__ lets you initialize, like a setup instructions
        self.name = name             # 'self' pertains to the 'current' variable/object using the class Player
        self.age = age               #    - if player1 uses the class Player, the self becomes player1
                                     #    - but if player 2 uses the class Player, the self becomes player2
    
    # This is what you call a 'method'
    # Simply means a function inside a class
    def greet(self):
        print(f"Hi may name is {self.name}")
        print(f"I am {self.age} years old.")
        print("Nice to meet you!")


# Now in order to use the class, we definee who would use it and what value will it have
# Simply a variable that will use class
# and has multiple value that will depend on the parameters of class
player1 = Player("Edward", 21)
player2 = Player("John", 43)


# Now shall we use the class using the variables we define
# Simply use the varible and what method we will use
player1.greet()



# Simply put using class is to shorten and make the codes cleaner.
# Rather than using a dictionary or list for each player, class could help you doing it.