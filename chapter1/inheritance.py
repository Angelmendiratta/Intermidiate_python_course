import random

class Animal:
    info = "I am an animal"

    def __init__(self, name):
        print("An animal is created")
        self.name = name


class Dog(Animal):
    info = "A furry little animal"

    def __init__(self, name):
        super().__init__(name)
        print("A dog is created")
        self.lucky_number = random.randint(1, 10)

    def bark(self):
        print(f"Woof! my name is {self.name} and my number is {self.lucky_number}.")

class Bulldog(Dog):
    def __init__(self, name):
        super().__init__(name)
        print("A bulldog is created")

dog1 =Bulldog("Pluto")

# print(dog1.info)
print(dog1.lucky_number)
