# # Descriptors are Python objects that customize
# # attribute access by implementing methods like __get__, __set__, and __delete__.
# # They allow fine-grained control over how class
# # attributes are managed and can be used with __slots__ to reduce memory usage.

# A descriptor is a class that defines one or more of the special methods: __get__, __set__, or __delete__.
# These are automatically triggered when an attribute is accessed, modified, or deleted.
# Python's built-in features like @property, staticmethod, and classmethod are built on descriptors.
# When combined with __slots__, descriptors help prevent dynamic memory allocation for
# unused attributes, making instances more memory-efficient.

class Descriptor:
    def __init__(self, name):
        self.name = name

    def __get__(self, instance, owner):
        print(f"Getting {self.name}")
        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        print(f"Setting {self.name} to {value}")
        instance.__dict__[self.name] = value


class Person:
    __slots__ = ['__dict__']
    name = Descriptor('name')

    def __init__(self, name):
        self.name = name


p = Person("Bharadwaj")
print(p.name)
