# Context management allows resources like files or network connections to be automatically cleaned up.
# The with statement simplifies this using special methods: __enter__() and __exit__().

# Instead of opening and manually closing files, Python provides with to ensure automatic cleanup.
# Custom objects can use context management by defining __enter__ and __exit__.

with open("sample.txt", "w") as f:
    f.write("Hello, Context Manager!")


class DemoContext:
    def __enter__(self):
        print("Entered Context!")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")


with DemoContext() as d:
    print("Inside the context block")
