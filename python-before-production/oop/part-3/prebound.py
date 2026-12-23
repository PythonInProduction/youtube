import random

if __name__ == "__main__":
    print(type(random.random.__self__).__name__)
    print(random.random.__self__ is random.seed.__self__)
    print(type(None)() is None)
