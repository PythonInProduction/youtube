from collections.abc import Callable
from dataclasses import dataclass

@dataclass
class Num:
    value: int

@dataclass
class Add:
    left: Num | Add
    right: Num | Add

def show(node: Num | Add) -> str:
    return handlers[type(node)](node)

handlers: dict[type, Callable[..., str]] = {
    Num: lambda node: str(node.value),
    Add: lambda node: f"({show(node.left)} + {show(node.right)})",
}

if __name__ == "__main__":
    print(show(Add(Num(1), Add(Num(2), Num(3)))))
