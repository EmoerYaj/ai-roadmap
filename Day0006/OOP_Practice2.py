### OOP Practice


class Students:
    def __init__(self, name, age, hobby):
        self.name = name
        self.age = age
        self.hobby = hobby

    def introduce(self):
        print(f"Hi!, My name is {self.name}.")
        print(f"I am {self.age} years old.")
        print(f"My hobby is to play {self.hobby}")



student01 = Students("Edward", 23, "Basketball")
student02 = Students("Paul", 22, "Chess")
student03 = Students("Steve", 23, "Poker")


student01.introduce()
student02.introduce()
student03.introduce()