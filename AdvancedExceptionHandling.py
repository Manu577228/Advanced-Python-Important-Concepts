# Advanced Exception Handling in Python includes custom exceptions, exception chaining, re-raising,
# and use of the else and finally blocks. These features allow precise control over how errors are caught and handled.

# You can define your own exception classes using inheritance.
# The else block runs only if no exception occurs.
# The finally block always executes—useful for cleanup.
# You can chain exceptions using raise ... from ....
# Use try-except-else-finally for comprehensive error handling.

class CustomError(Exception):
    def __init__(self, message):
        self.message = message


def divide(a, b):
    try:
        if b == 0:
            raise CustomError("Cannot divide by zero!")
        result = a / b

    except CustomError as ce:
        print("Caught CustomError:", ce.message)
    except Exception as e:
        print("General Exception:", e)
    else:
        print("Division result:", result)
    finally:
        print("execution finished.")


divide(10, 2)
divide(10, 0)
