class Config:
    _instance = None

    def __init__(self, path: str) -> None:
        self.path = path

    @classmethod
    def instance(cls) -> Config:
        if cls._instance is None:
            cls._instance = cls("prod.toml")
        return cls._instance

if __name__ == "__main__":
    print(Config.instance() is Config.instance())
