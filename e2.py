# demo.py
import math

def greet(name):
    return f"Hello, {name}!"

# Basic data structures
fruits = ["apple", "banana", "mango"]
info = {"name": "Alice", "age": 25}

# Loop and condition
for fruit in fruits:
    if fruit.startswith("m"):
        print(f"Favorite: {fruit}")

# Math
print(f"Square root of 144: {math.sqrt(144)}")
print(greet(info["name"]))   