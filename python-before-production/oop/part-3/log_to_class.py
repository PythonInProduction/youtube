import sys
from collections.abc import Callable
from typing import Any, TextIO

class log_call:
    def __init__(self, file: TextIO) -> None:
        self.file = file

    def __call__(self, original_function: Callable[..., Any]) -> Callable[..., Any]:
        def new_function(*args: Any, **kwargs: Any) -> Any:
            print(f"calling {original_function.__name__}", file=self.file)
            return original_function(*args, **kwargs)
        return new_function

@log_call(file=sys.stderr)
def fetch_weather(*, city: str, units: str) -> None:
    ...

if __name__ == "__main__":
    fetch_weather(city="Berlin", units="Celsius")
