# Functional Programming is a programming paradigm where functions are treated as 
# first-class citizens, and operations avoid mutable state and side effects. 
# Python supports functional programming through features like map, filter, reduce, and lambda functions.

# You can pass functions as arguments, return them from other functions, and store them in variables.
# Functional programming uses pure functions (no side effects), immutability, and higher-order functions.
# Core tools: map(), filter(), reduce() from functools, and lambda.

from functools import reduce

def square(x):
    return x * x

nums = [1, 2, 3, 4, 5]

squared = list(map(square, nums))

evens = list(filter(lambda x: x % 2 == 0, nums))

total = reduce(lambda a, b: a + b, nums)

print("Squared:", squared)
print("Evens:", evens)
print("Total Sum:", total)