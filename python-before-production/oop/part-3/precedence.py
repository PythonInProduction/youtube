class Limit:
    def __init__(self, max_per_hour: int) -> None:
        self.max_per_hour = max_per_hour
        self._events: list[float] = []

    @property
    def remaining(self) -> int:
        return self.max_per_hour - len(self._events)

    def expire(self, now: float) -> None:
        self._events = [t for t in self._events if now - t <= 3600]

if __name__ == "__main__":
    limit = Limit(5)
    limit.expire = "gone"
    print(limit.expire)
    print(vars(limit))
    limit.remaining = 0
