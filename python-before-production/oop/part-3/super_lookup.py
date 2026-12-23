class Notifier:
    def send(self, alert: str) -> None:
        print(f"[{type(self).__name__}] {alert}")

class SlackNotifier(Notifier):
    def send(self, alert: str) -> None:
        print("posting to Slack")
        super().send(alert)

if __name__ == "__main__":
    slack = SlackNotifier()
    slack.send("disk full")
    print(SlackNotifier.__mro__)
    print(super(SlackNotifier, slack).send.__func__ is Notifier.send)
