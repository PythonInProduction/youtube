class SlackNotifier:
    def __init__(self, channel: str) -> None:
        self.channel = channel

    @classmethod
    def from_config(cls, config: dict[str, str]) -> SlackNotifier:
        return cls(config["channel"])

    @staticmethod
    def valid(channel: str) -> bool:
        return channel.startswith("#")

if __name__ == "__main__":
    slack = SlackNotifier.from_config({"channel": "#ops"})
    print(slack.channel)
    print(type(SlackNotifier.__dict__["from_config"]).__name__)
    print(slack.from_config.__self__ is SlackNotifier)
    print(type(SlackNotifier.__dict__["valid"]).__name__)
    print(type(slack.valid).__name__)
