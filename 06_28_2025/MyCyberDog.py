class Dog:
    def __init__(self, name:str, age:int):
        self.name = name
        self.age = age
        self.a = 1

    def bark(self):
        return f"{self.name} says Woof!"