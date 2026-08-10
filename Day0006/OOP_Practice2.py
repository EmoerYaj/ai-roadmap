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

    def practicing(self):
        print(f"{self.name} is practicing {self.hobby}.")

    def compete(self):
        print(f"{self.name} is competing on a {self.hobby} tournament.")



student01 = Students("Edward", 23, "Basketball")
student02 = Students("Paul", 22, "Chess")
student03 = Students("Steve", 23, "Poker")


student01.introduce()
student02.introduce()
student03.introduce()

student01.practicing()
student01.compete()

student02.practicing()
student02.compete()

student03.practicing()
student03.compete()