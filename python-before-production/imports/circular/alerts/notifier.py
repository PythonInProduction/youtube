from alerts.limiter import MAX_PER_HOUR

def send(alert: str) -> None:
    print(f"{alert} (max {MAX_PER_HOUR})")
