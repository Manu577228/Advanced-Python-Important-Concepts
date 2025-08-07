# Python manages memory automatically using reference counting and a cyclic garbage collector. 
# It reclaims memory by tracking and removing unused objects.

# Each object has a reference count. When count drops to zero, memory is freed.
# Python also handles cyclic references (like mutual references) using a cyclic GC.
# Developers can manually control GC using the gc module (rarely needed).

import gc

class A:
    def __init__(self):
        self.b = None

class B:
    def __init__(self):
        self.a = None

a = A()
b = B()
a.b = b
b.a = a

del a
del b

unreachable = gc.collect()
print("Unreachable Objects Collected:", unreachable)