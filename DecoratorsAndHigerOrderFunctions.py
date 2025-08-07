# A decorator is a function that modifies another function’s behavior without changing its source code. 
# Higher-order functions are functions that take other functions as arguments or return them.

# Higher-order function: Accepts/returns a function.
# Decorator: A special higher-order function that wraps another function to 
# add extra features like logging, authorization, etc.

def greet(func):
    def wrapper():
        print("Hello,")
        func()
        print("Nice to meet you!")
    return wrapper

def say_name():
    print("My name is Bharadwaj.")

decorated = greet(say_name)
decorated()

@greet
def introduce():
    print("I teach Python on youtube")

introduce()

