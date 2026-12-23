from notifiers import SlackNotifier

if __name__ == "__main__":
    slack = SlackNotifier("ops", "https://hooks.example/abc")
    function = SlackNotifier.__dict__["send"]
    print(hasattr(function, "__get__"), hasattr(function, "__set__"))
    bound = function.__get__(slack, SlackNotifier)
    print(bound == slack.send)
    print(bound.__func__ is function, bound.__self__ is slack)
    bound("disk full")
    SlackNotifier.send(slack, "disk full")
