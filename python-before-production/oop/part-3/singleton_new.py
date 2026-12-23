class Config:
    _instance = None

    def __new__(cls, path: str) -> Config:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, path: str) -> None:
        self.path = path

if __name__ == "__main__":
    a = Config("prod.toml")
    b = Config("dev.toml")
    print(a is b)
    print(a.path)
