from dataclasses import dataclass
from functools import singledispatch

@dataclass
class Num:
    value: int

@dataclass
class Add:
    left: Num | Add
    right: Num | Add

@singledispatch
def show(node: object) -> str:
    raise TypeError(type(node).__name__)

@show.register
def _(node: Num) -> str:
    return str(node.value)

@show.register
def _(node: Add) -> str:
    return f"({show(node.left)} + {show(node.right)})"

if __name__ == "__main__":
    print(show(Add(Num(1), Add(Num(2), Num(3)))))
