class Notifier:
    def __init__(self, name: str) -> None:
        self.name = name

    def send(self, alert: str) -> None:
        raise NotImplementedError

class SlackNotifier(Notifier):
    def __init__(self, name: str, webhook: str) -> None:
        super().__init__(name)
        self.webhook = webhook

    def send(self, alert: str) -> None:
        print(f"[slack:{self.name}] {alert}")
