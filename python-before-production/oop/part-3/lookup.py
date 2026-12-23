from notifiers import SlackNotifier

if __name__ == "__main__":
    slack = SlackNotifier("ops", "https://hooks.example/abc")
    print("name" in vars(slack), "name" in vars(SlackNotifier))
    print("send" in vars(slack), "send" in vars(SlackNotifier))
    print(SlackNotifier.__mro__)
    slack.send = "gone"
    print(slack.send)
    print(type(SlackNotifier.send).__name__)
