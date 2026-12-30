print(__name__)

def send(alert: str) -> None:
    print(f"[#ops] {alert}")

if __name__ == "__main__":
    send("test alert")
