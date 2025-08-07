# Type Hinting is a way to indicate the expected data types of variables, 
# function arguments, and return values using Python’s typing module.
# Static Typing allows tools like mypy to catch type errors before runtime, improving code reliability and readability.

# Python is dynamically typed, but starting from version 3.5+, it supports optional static typing via type hints.

# You can annotate variables and functions with expected types using 
# built-in types or the typing module (e.g., List, Tuple, Dict, Optional, etc.).

# Tools like mypy or IDEs like PyCharm can analyze these annotations to detect potential bugs before execution.

from typing import List, Tuple

def add_numbers(nums: List[int]) -> int:
    total: int = 0
    for n in nums:
        total += n
    return total

def person__info(name: str, age: int) -> Tuple[str, int]:
    return (name, age)

from typing import Optional

def divide(a: int, b: int) -> Optional[float]:
    if b == 0:
        return None
    return a / b

print(add_numbers([1, 2, 3]))
print(person__info("Bharadwaj", 31))
print(divide(10, 2))
print(divide(10, 0))