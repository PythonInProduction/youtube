import config

def send(alert: str) -> None:
    print(f"[{config.CHANNEL}] {alert}")
