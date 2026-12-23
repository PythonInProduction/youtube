from datetime import datetime, timedelta

class MaintenanceWindow:
    def __init__(self, start: datetime, hours: int) -> None:
        self.start = start
        self.end = start + timedelta(hours=hours)

    def __contains__(self, when: datetime) -> bool:
        return self.start <= when < self.end

if __name__ == "__main__":
    window = MaintenanceWindow(datetime(2026, 10, 19, 2), hours=2)
    print(datetime(2026, 10, 19, 3) in window)
    print(datetime(2026, 10, 19, 9) in window)
