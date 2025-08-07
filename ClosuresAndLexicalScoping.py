# A closure is a function object that remembers variables from its enclosing scope even if that scope is no longer active. 
# Lexical scoping means that a function remembers the variables where it was defined, not where it was called.

# Python uses lexical scope, meaning inner functions capture variables defined in their surrounding scope.
# A closure occurs when an inner function uses a variable from the outer function, 
# and that outer function has finished execution.

def outer(msg):
    def inner():
        print("Mesage:", msg)
    return inner

greet = outer("Hello from Closure!")
greet()