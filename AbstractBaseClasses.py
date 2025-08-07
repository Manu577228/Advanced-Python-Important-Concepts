# Abstract Base Classes (ABCs) in Python define a blueprint for other 
# classes by enforcing certain methods to be implemented in subclasses.
# They use the abc module and cannot be instantiated directly.

# Python supports abstraction through the abc (Abstract Base Class) module.
# ABCs are useful when you want to ensure all subclasses follow a particular structure (e.g., implement certain methods).
# They are created by inheriting from ABC and using the @abstractmethod decorator.
# Attempting to instantiate a class that hasn’t implemented all abstract methods will raise an error.

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Bark"
    
class Cat(Animal):
    def sound(self):
        return "Meow"
    
# a = Animal()
    
d = Dog()
print(d.sound())

c = Cat()
print(c.sound())
