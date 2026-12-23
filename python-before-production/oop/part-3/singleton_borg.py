from typing import Any

class Config:
    _shared: dict[str, Any] = {}

    def __init__(self) -> None:
        self.__dict__ = self._shared

if __name__ == "__main__":
    a = Config()
    b = Config()
    a.path = "prod.toml"
    print(a is b)
    print(b.path)
