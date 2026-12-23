import functools

from config import Config

@functools.cache
def settings() -> Config:
    return Config("prod.toml")

if __name__ == "__main__":
    print(settings() is settings())
