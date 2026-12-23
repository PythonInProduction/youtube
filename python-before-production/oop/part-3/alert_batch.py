from collections.abc import Iterator

class AlertBatch:
    def __init__(self) -> None:
        self.alerts: list[str] = []

    def add(self, alert: str) -> None:
        self.alerts.append(alert)

    def __len__(self) -> int:
        return len(self.alerts)

    def __iter__(self) -> Iterator[str]:
        return iter(self.alerts)

if __name__ == "__main__":
    batch = AlertBatch()
    batch.add("disk full")
    batch.add("cpu hot")
    print(len(batch))
    for alert in batch:
        print(alert)
