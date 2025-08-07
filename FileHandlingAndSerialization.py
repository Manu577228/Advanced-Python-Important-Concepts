# File handling in Python allows reading from and writing to files using functions like open(), read(), and write().
# Serialization is the process of converting Python objects into byte streams (or JSON) for storage or transmission.

# File handling modes include:

# 'r': read, 'w': write (overwrite), 'a': append, 'b': binary, 'x': exclusive creation.

# You can open files using with open(...) as f: to ensure auto-closing.

# Serialization is done using:

# pickle → for Python-native binary format (not human-readable)

# json → for text-based format (human-readable and language-independent)

import json
import pickle

with open("sample1.txt", "w") as f:
    f.write("Hello from Bharadwaj!\n")
    f.write("Welcome to file handling!\n")

with open("sample1.txt", "r") as f:
    content = f.read()
    print("File Content: \n", content)

data = {"name": "Bharadwaj", "age": 31,
        "languages": ["Python", "Java", "Javascript"]}

with open("data.json", "w") as f:
    json.dump(data, f)

with open("data.json", "r") as f:
    loaded_data = json.load(f)
    print("JSON Loaded:", loaded_data)

with open("data.pkl", "wb") as f:
    pickle.dump(data, f)

with open("data.pkl", "rb") as f:
    binary_loaded = pickle.load(f)
    print("Pickle Loaded:", binary_loaded)
