from alerts.notifier import send

def dispatch(alert: str) -> None:
    send(alert)
