from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self) -> str:
        pass

class Dog(Animal):
    def speak(self) -> str:
        return "Гав!"

class Cat(Animal):
    def speak(self) -> str:
        return "Мяу!"

class AnimalFactory:
    def create_animal(self, kind: str) -> Animal:
        kind = kind.strip().lower()
        if kind == "dog":
            return Dog()
        if kind == "cat":
            return Cat()
        raise ValueError(f"Unknown animal kind: {kind}")

# код для использования
if __name__ == "__main__":
    factory = AnimalFactory()
    a1 = factory.create_animal("dog")
    a2 = factory.create_animal("cat")
    print(a1.speak())  # Гав!
    print(a2.speak())  # Мяу!
