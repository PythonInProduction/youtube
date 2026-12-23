import types
from collections.abc import Callable
from typing import Any

from log_call_class import log_call

class log_call_bound(log_call):
    def __get__(self, instance: object, owner: type | None = None) -> Callable[..., Any]:
        if instance is None:
            return self
        return types.MethodType(self, instance)

class SlackNotifier:
    def __init__(self, name: str) -> None:
        self.name = name

    @log_call_bound
    def send(self, alert: str) -> None:
        print(f"[slack:{self.name}] {alert}")

if __name__ == "__main__":
    slack = SlackNotifier("ops")
    print(type(slack.send).__name__)
    slack.send("disk full")
