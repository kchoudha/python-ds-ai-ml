"""
Object-Oriented Programming Concepts
Classes, Inheritance, Polymorphism, and Encapsulation
"""


class Animal:
    """Base class for animals."""
    
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def speak(self):
        return f"{self.name} makes a sound"
    
    def __str__(self):
        return f"{self.__class__.__name__}(name={self.name}, age={self.age})"


class Dog(Animal):
    """Dog class inheriting from Animal."""
    
    def speak(self):
        return f"{self.name} barks: Woof!"


class Cat(Animal):
    """Cat class inheriting from Animal."""
    
    def speak(self):
        return f"{self.name} meows: Meow!"


class Person:
    """Person class demonstrating encapsulation."""
    
    def __init__(self, name, age):
        self.name = name
        self._age = age  # Protected attribute
        self.__salary = 50000  # Private attribute
    
    def get_age(self):
        return self._age
    
    def set_age(self, age):
        if age > 0:
            self._age = age
        else:
            print("Age must be positive!")
    
    def get_salary(self):
        return self.__salary
    
    def __repr__(self):
        return f"Person('{self.name}', {self._age})"


def demonstrate_classes():
    """Demonstrates basic class concepts."""
    print("=" * 60)
    print("OBJECT-ORIENTED PROGRAMMING: CLASSES")
    print("=" * 60)
    
    print("\n1. CLASS CREATION AND INSTANTIATION")
    print("   class Animal:")
    print("       def __init__(self, name, age):")
    print("           self.name = name")
    print("           self.age = age")
    print("       def speak(self):")
    print("           return f'{self.name} makes a sound'")
    
    animal = Animal("Generic", 5)
    print(f"\n   animal = Animal('Generic', 5)")
    print(f"   animal.name = '{animal.name}'")
    print(f"   animal.age = {animal.age}")
    print(f"   animal.speak() = '{animal.speak()}'")
    
    print("\n2. MULTIPLE INSTANCES")
    dog = Animal("Buddy", 3)
    cat = Animal("Whiskers", 2)
    print(f"   dog = Animal('Buddy', 3) → {dog}")
    print(f"   cat = Animal('Whiskers', 2) → {cat}")
    
    print("\n3. ENCAPSULATION")
    person = Person("Alice", 25)
    print(f"   person = Person('Alice', 25)")
    print(f"   person.name = '{person.name}' (public)")
    print(f"   person._age = {person._age} (protected)")
    print(f"   person.get_salary() = ${person.get_salary()} (private access)")
    
    print("\n" + "=" * 60)


def demonstrate_inheritance():
    """Demonstrates inheritance."""
    print("\n" + "=" * 60)
    print("OBJECT-ORIENTED PROGRAMMING: INHERITANCE")
    print("=" * 60)
    
    print("\n1. INHERITANCE HIERARCHY")
    print("   class Animal: ...")
    print("   class Dog(Animal): ...")
    print("   class Cat(Animal): ...")
    
    dog = Dog("Rex", 4)
    cat = Cat("Luna", 3)
    
    print(f"\n2. POLYMORPHISM THROUGH INHERITANCE")
    print(f"   dog = Dog('Rex', 4)")
    print(f"   cat = Cat('Luna', 3)")
    print(f"   dog.speak() = '{dog.speak()}'")
    print(f"   cat.speak() = '{cat.speak()}'")
    
    print(f"\n3. ISINSTANCE CHECK")
    print(f"   isinstance(dog, Dog) = {isinstance(dog, Dog)}")
    print(f"   isinstance(dog, Animal) = {isinstance(dog, Animal)}")
    print(f"   isinstance(cat, Dog) = {isinstance(cat, Dog)}")
    
    print("\n" + "=" * 60)


def demonstrate_polymorphism():
    """Demonstrates polymorphism."""
    print("\n" + "=" * 60)
    print("OBJECT-ORIENTED PROGRAMMING: POLYMORPHISM")
    print("=" * 60)
    
    print("\n1. POLYMORPHIC BEHAVIOR")
    animals = [
        Dog("Buddy", 3),
        Cat("Whiskers", 2),
        Dog("Max", 5),
    ]
    
    print("   animals = [Dog('Buddy', 3), Cat('Whiskers', 2), Dog('Max', 5)]")
    print("\n   for animal in animals:")
    print("       print(animal.speak())")
    print("\n   Output:")
    for animal in animals:
        print(f"      {animal.speak()}")
    
    print("\n" + "=" * 60)


if __name__ == "__main__":
    demonstrate_classes()
    demonstrate_inheritance()
    demonstrate_polymorphism()
