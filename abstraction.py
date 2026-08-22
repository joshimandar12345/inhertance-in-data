from abc import ABC, abstractmethod


class animal(ABC):

    def __init__(self,name,habitat):
        self.name = name 
        self.habitat = habitat

    def print_info(self):
        print(f"Name: {self.name}, Habitat: {self.habitat}")

        @abstractmethod
        def speak(self):
            pass

class Dog(animal):
    def __init__(self, name, habitat):
        super().__init__(name, habitat)

    def speak(self):
        return f"{self.name} barks: Woof! Woof!"
