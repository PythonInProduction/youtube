from alerts.notifier import send

MAX_PER_HOUR = 5

def dispatch(alert: str) -> None:
    send(alert)
