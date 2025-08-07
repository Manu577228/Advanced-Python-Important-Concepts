# Modules are single Python files (.py) containing functions, classes, or variables.
# Packages are directories containing multiple modules with an 
# __init__.py file, allowing logical organization of code across files and folders.

# Python encourages modular design using modules (individual files) and packages (folder structures).

# Modules can be imported using import module_name or from module_name import something.

# Packages must contain an __init__.py file (can be empty or initialize package content).

# This design helps in reusability, maintainability, and collaboration in large-scale projects.

from math_utils.operations import add, subtract
from math_utils.geometry import area_of_rectangle, perimeter_of_rectangle

print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Area:", area_of_rectangle(4, 5))
print("Perimeter:", perimeter_of_rectangle(4, 5))

from math_utils import add, perimeter_of_rectangle
print("Direct Call:", add(2, 3))


