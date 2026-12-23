from typing import Protocol

class Notifier(Protocol):
    def send(self, alert: str) -> None: ...

class SlackNotifier:
    def __init__(self, name: str) -> None:
        self.name = name

    def send(self, alert: str) -> None:
        print(f"[slack:{self.name}] {alert}")

class FakeNotifier:
    def __init__(self) -> None:
        self.sent: list[str] = []

    def send(self, alert: str) -> None:
        self.sent.append(alert)

def dispatch(notifiers: list[Notifier], alert: str) -> None:
    for notifier in notifiers:
        notifier.send(alert)

if __name__ == "__main__":
    fake = FakeNotifier()
    dispatch([SlackNotifier("ops"), fake], "disk full")
    print(fake.sent)
