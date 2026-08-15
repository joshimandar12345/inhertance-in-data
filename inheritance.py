class Animal:
    def __init__(self, name):
        self.name = name

    def print_info(self):
        print(f"Name: {self.name}")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

d = Dog("Buddy", "Golden retriever")
print(d.name)