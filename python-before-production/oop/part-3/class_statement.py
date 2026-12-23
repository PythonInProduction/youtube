def init(self, name: str) -> None:
    self.name = name

def send(self, alert: str) -> None:
    print(f"[slack:{self.name}] {alert}")

SlackNotifier = type("SlackNotifier", (), {"__init__": init, "send": send})

if __name__ == "__main__":
    SlackNotifier("ops").send("disk full")
    print(type(SlackNotifier) is type)
    print(SlackNotifier.__dict__["send"] is send)
