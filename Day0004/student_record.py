# This is a Program the ask the user for his data
# and store it on a txt file and display those data


## Ask the user for input

print("COMPLETE THE DATA BELOW:\n")

name = input("Full Name:")
age = input("Age:")
course = input("Course:")

with open("Day0004/Student_Records.txt", "w") as file:
    file.write(f"Full Name: {name}\nAge: {age}\nCourse: {course}")

with open("Day0004/Student_Records.txt", "r") as file:
    print(file.read())