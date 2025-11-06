from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self) -> str: ...

class Kitten(Animal):
    def speak(self) -> str:
        return "meow"

class Puppy(Animal):
    def speak(self) -> str:
        return "woof"

class Bunny(Animal):
    def speak(self) -> str:
        return "squeak"

class Otter(Animal):
    def speak(self) -> str:
        return "chirp"

class Hedgehog(Animal):
    def speak(self) -> str:
        return "snuffle"

def chorus(animals):
    return " ".join(a.speak() for a in animals)

print(chorus([Kitten(), Puppy(), Bunny(), Otter(), Hedgehog()]))
