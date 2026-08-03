
name = "YAJ"
#change from int var (age=23) to string var (age="23")
#age = 23
age = "23"
dream = "AI Engineer"

print(name)
print(age)
print(dream)

#can not put string and int variablr on one line using basic '+'
#must change the age from int var to str var
print("My name is " + name +" "+ age + " years old. My dream is to become a " + dream)



#differnce of str var to int var
# String(str) = use "" to store strings or set of words on a variable
# Integer(int) = doesn't use "" to store integers or numbers that can be used on arithmetic equations

#str var
strvalue1 = "2"
strvalue2 = "3"

#int var
intvalue1 = 2
intvalue2 = 3

print(strvalue1 + strvalue2) #Expected Output: 23
print(intvalue1 + intvalue2) #Expected Output: 5

#remove '#' before print to show error
#print(strvalue1 + intvalue1) #Expected Output: Error
