# A metaclass in Python is a class of a class — it defines how classes behave. Type magic refers to the internal mechanisms like __new__, __init__, and 
# the type() function that create and manage classes dynamically.

# Normally, classes create objects. Metaclasses create classes.
# The default metaclass in Python is type.
# You can control class creation by defining a custom metaclass using type or by overriding __new__.

class Meta(type):
    def __new__(cls, name, bases, dct):
        print("Creating class:", name)
        dct['greet'] = lambda self: print("Hello from", name)
        return super().__new__(cls, name, bases, dct)
    
class Person(metaclass=Meta):
    def __init__(self, name):
        self.name = name

p = Person("Bharadwaj")
p.greet()

