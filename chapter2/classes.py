import random


class Dog:
    info = "A furry little animal"

    def __init__(self, name):
        print("I am a dog")
        self.lucky_number = random.randint(1, 10)
        self.name = name

    def bark(self):
        print(f"Woof! my name is {self.name} and my number is {self.lucky_number}.")


dog1 = Dog("Pluto")
dog2 = Dog("Oreo")

dog1.bark()
dog2.bark()

