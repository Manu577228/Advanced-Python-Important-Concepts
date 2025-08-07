# Introspection is the ability of a Python program to examine the type or properties of an object at runtime.
# Reflection goes further by modifying or interacting with objects dynamically using their names or structures.

# Python treats everything as an object, allowing inspection using functions like type(), id(), dir(), and getattr().

# Introspection is about examining objects, while reflection allows modifying or invoking parts of the object dynamically.

# Useful in debugging, metaprogramming, and building tools like serializers, debuggers, or ORMs.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def greet(self):
        return f"Hello, {self.name}"
    
emp = Employee("Bharadwaj2", 20000)

print(type(emp))
print(dir(emp))
print(hasattr(emp, 'name'))
print(getattr(emp, 'salary'))

method_name = 'greet'
method = getattr(emp, method_name)
print(method())

setattr(emp, 'role', 'Data Engineer')
print(emp.role)

