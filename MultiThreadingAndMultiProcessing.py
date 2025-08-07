# Multithreading runs tasks concurrently using threads in the same process, ideal for I/O-bound tasks.
# Multiprocessing creates separate processes and is ideal for
# CPU-bound tasks since it bypasses Python’s Global Interpreter Lock (GIL).

# Threading is useful when tasks spend time waiting (like file I/O).
# Multiprocessing uses multiple CPUs to do real parallelism for heavy calculations.

import threading
import multiprocessing
import time


def thread_task():
    print("Thread start")
    time.sleep(2)
    print("Thread end")


def process_task():
    print("Process start")
    time.sleep(2)
    print("Process end")


if __name__ == '__main__':
    t = threading.Thread(target=thread_task)
    t.start()

    p = multiprocessing.Process(target=process_task)
    p.start()

    t.join()
    p.join()
