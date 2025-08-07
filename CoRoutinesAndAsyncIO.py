# Coroutines are special functions that can pause and 
# resume execution using await. Async IO allows you to write non-blocking code, 
# ideal for I/O-bound tasks like API calls, file access, or database operations.

# Use async def to define coroutines and await to pause execution.
# The event loop schedules multiple async tasks without blocking the program.
# Unlike threads, coroutines are lightweight and use cooperative multitasking.

import asyncio

async def fetch_data():
    print("Start fetching...")
    await asyncio.sleep(2)
    print("Done fetching!")
    return {"data": 123}

async def main():
    print("Program Started")
    result = await fetch_data()
    print("Result:", result)

asyncio.run(main())
