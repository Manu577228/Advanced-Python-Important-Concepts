# Reflection is the ability of a program to inspect and interact with its own structure at runtime.
# Dynamic code execution means executing code dynamically using functions like eval() or exec().

# Python provides built-in functions like getattr(), setattr(), and hasattr() to
# inspect and manipulate objects during runtime.

# eval() evaluates and executes a Python expression (returns a value).

# exec() executes statements or blocks of code (does not return a value).

# Use cases: REPLs, scripting interfaces, plugins, AI interpreters, or when code is stored externally (e.g., databases).

class Calculator:
    def add(self, a, b):
        return a + b

    def multiply(self, a, b):
        return a * b

calc = Calculator()
operation = "add"
method = getattr(calc, operation)
print("Dynamic Call:", method(5, 3))

setattr(calc, "author", "Bharadwaj")
print("Author:", calc.author)

expression = "5 + 7 * 2"
result = eval(expression)
print("Eval Result:", result)

code_block = """
def greet(name):
    return f"Hello, {name}!"
"""

exec(code_block)
print(greet("Bharadwaj"))
