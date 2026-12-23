from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, alert: str) -> None: ...

class SlackNotifier(Notifier):
    def __init__(self, name: str) -> None:
        self.name = name

    def send(self, alert: str) -> None:
        print(f"[slack:{self.name}] {alert}")

class FakeNotifier:
    def send(self, alert: str) -> None:
        print("recorded")

if __name__ == "__main__":
    print(isinstance(SlackNotifier("ops"), Notifier))
    print(isinstance(FakeNotifier(), Notifier))
    Notifier()
