class Limit:
    def __init__(self, max_per_hour: int) -> None:
        self.max_per_hour = max_per_hour

    @property
    def max_per_hour(self) -> int:
        return self._max_per_hour

    @max_per_hour.setter
    def max_per_hour(self, value: int) -> None:
        if value <= 0:
            raise ValueError("max_per_hour must be positive")
        self._max_per_hour = value

if __name__ == "__main__":
    limit = Limit(5)
    print(vars(limit))
    print(type(Limit.max_per_hour).__name__)
    print(hasattr(property, "__get__"), hasattr(property, "__set__"))
    limit.max_per_hour = 0
