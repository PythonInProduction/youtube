from log_call_class import log_call

@log_call
def fetch_weather(*, city: str, units: str) -> str:
    "Fetch the weather for a city."
    return f"{city}: 12 {units}"

if __name__ == "__main__":
    print(fetch_weather(city="Berlin", units="Celsius"))
    print(fetch_weather.__name__)
    print(type(fetch_weather).__name__)
