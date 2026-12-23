class Config:
    def __init__(self, path: str) -> None:
        self.path = path

config = Config("prod.toml")
