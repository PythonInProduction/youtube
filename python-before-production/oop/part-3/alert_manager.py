from typing import Protocol

from notifiers import SlackNotifier
from rate_limiter_v5 import RateLimiter

class Limiter(Protocol):
    def allow(self) -> str: ...

class Notifier(Protocol):
    def send(self, alert: str) -> None: ...

class AlertManager:
    def __init__(self, limiter: Limiter, notifiers: list[Notifier]) -> None:
        self.limiter = limiter
        self.notifiers = notifiers

    def dispatch(self, alert: str) -> None:
        if self.limiter.allow() != "allowed":
            return
        for notifier in self.notifiers:
            notifier.send(alert)

if __name__ == "__main__":
    notifiers: list[Notifier] = [SlackNotifier("ops", "https://hooks.example/abc")]
    manager = AlertManager(RateLimiter(2), notifiers)
    manager.dispatch("disk full")
