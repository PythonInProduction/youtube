from typing import Any

class SingletonMeta(type):
    def __call__(cls, *args: Any) -> Any:
        if not hasattr(cls, "_instance"):
            cls._instance = super().__call__(*args)
        return cls._instance

class Config(metaclass=SingletonMeta):
    def __init__(self, path: str) -> None:
        self.path = path

if __name__ == "__main__":
    a = Config("prod.toml")
    b = Config("dev.toml")
    print(a is b)
    print(a.path)
