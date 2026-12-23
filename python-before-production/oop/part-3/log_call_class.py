import functools
from collections.abc import Callable
from typing import Any

class log_call:
    def __init__(self, original_function: Callable[..., Any]) -> None:
        functools.update_wrapper(self, original_function)
        self.original_function = original_function

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        print(f"calling {self.original_function.__name__}")
        return self.original_function(*args, **kwargs)
