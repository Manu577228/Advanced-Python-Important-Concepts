# Logging provides a way to track events and debug information while running Python programs.
# Debugging is the process of identifying and fixing bugs using tools like pdb or IDE breakpoints.

# Instead of using print() for tracing, the logging module offers multiple logging levels:
# DEBUG, INFO, WARNING, ERROR, and CRITICAL.

# Logs can be saved to a file, formatted with timestamps, and filtered by severity.

# For step-by-step debugging, Python provides the pdb module (Python Debugger), which lets you:

# Pause execution with pdb.set_trace()

# Step through code line by line

# Inspect variables in real-time

import logging
import pdb

logging.basicConfig(
    level = logging.DEBUG,
    format="%(asctime)s [%(levelname)s]: %(message)s",
    filename="app.log",
    filemode="w"
)

def divide(a, b):
    logging.info(f"Dividing {a} by {b}")

    pdb.set_trace()

    if b == 0:
        logging.error("Attempted division by zero")
        return None
    result = a / b
    logging.debug(f"Result: {result}")
    return result

print("Result:", divide(10, 2))
print("Result:", divide(5, 0))   