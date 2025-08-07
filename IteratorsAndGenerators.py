# Iterators are objects that can be iterated upon, like lists and tuples.
# Generators are a simple way to create iterators using functions and the yield keyword.

# Iterator: Any object with __iter__() and __next__() methods. It remembers its state between calls.
# Generator: A function that yields values one at a time using yield.
# It’s memory-efficient because it doesn't store all values in memory.

class Counter:
    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.end:
            raise StopIteration
        else:
            num = self.current
            self.current += 1
            return num


for i in Counter(1, 3):
    print(i)


def count_up(start, end):
    while start <= end:
        yield start
        start += 1


for i in count_up(1, 3):
    print(i)
