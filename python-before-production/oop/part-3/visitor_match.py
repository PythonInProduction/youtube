from dataclasses import dataclass

@dataclass
class Num:
    value: int

@dataclass
class Add:
    left: Num | Add
    right: Num | Add

def show(node: Num | Add) -> str:
    match node:
        case Num(value):
            return str(value)
        case Add(left, right):
            return f"({show(left)} + {show(right)})"

if __name__ == "__main__":
    print(show(Add(Num(1), Add(Num(2), Num(3)))))
