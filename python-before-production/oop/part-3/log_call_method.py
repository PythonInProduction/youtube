from log_call_class import log_call

class SlackNotifier:
    def __init__(self, name: str) -> None:
        self.name = name

    @log_call
    def send(self, alert: str) -> None:
        print(f"[slack:{self.name}] {alert}")

if __name__ == "__main__":
    slack = SlackNotifier("ops")
    print(type(slack.send).__name__)
    slack.send("disk full")
