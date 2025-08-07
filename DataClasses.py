# Data Classes in Python are a concise way to create classes that mainly store data.
# Introduced in Python 3.7, they automatically generate boilerplate code like __init__(), __repr__(), and __eq__().

# Normally, when creating classes to store data, we manually define methods like __init__, __repr__, etc.

# With @dataclass from the dataclasses module, Python automatically creates these methods based on the declared fields.

# It simplifies code, improves readability, and still allows customization.

# You can also control behavior using options like frozen=True
# (makes instances immutable), order=True (adds comparison methods), and default values.

from dataclasses import dataclass


@dataclass
class Person:
    name: str
    age: int


@dataclass
class Product:
    id: int
    name: str
    price: float = 0.0


p1 = Person("Bharadwaj1", 31)
p2 = Person("Bharadwaj1", 31)
p3 = Person("Bharadwaj3", 18)

print(p1)

print(p1 == p2)
print(p1 == p3)

prod1 = Product(101, "Laptop", 85000.0)
prod2 = Product(102, "Mouse")

print(prod1)
print(prod2)
