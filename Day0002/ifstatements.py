### IF STATEMENT

## {if} {elif} {else}


# Example 1 if and else

#Age Checker
age = int(input("What is your age: "))

if age >= 18:
    print("You are a Adult\n")
else:
    print("You are a Minor\n")


# Example 2 if elif and else

# Score grader
score = int(input("What is your score: "))

if score == 100:
    print("Perfect Score")
if score >= 90:
    print("Exellent Score")
elif score >= 80:
    print("Great Score")
elif score >= 70:
    print("Good Score")
else:
    print("Try better next time")

print("\n\n")

## AGE CHECKER EXTENDED
name = str(input("What is your name: "))
age = int(input("What is your age: "))

print(f"\nHello {name}")

#Added a validation if user tries to put negative numbers
if age < 0:
     print("Please enter your real age")

# Sort first by minor and adult
# Minor 0-17 years Old
elif age >= 0 and age <= 17:
    print("You are a Minor\n")
    if age <= 12:
        print("And still a child")
        print(f"And you are {12-age} years away from becoming a teen")
        print(f"And {18-age} years away from becoming a Adult")
    
    else:
            print("You are a Teen")
            print(f"And are {18-age} years away from becoming a Adult")

# Adult 18 years old and above  
else:
    print("So you are already an Adult\n")
    
    if age >= 18 and age <=30:
            print("A young adult to be exact")
            print(f"And you are {60-age}, away from retirement")
    
    elif age >= 31 and age <= 59:
            print("You are a middle-aged adult")
            print(f"And you are {60-age} away from retirement")
    else:
         print("You are already at retirement age.")
