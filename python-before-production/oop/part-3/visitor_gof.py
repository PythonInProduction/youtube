from abc import ABC, abstractmethod

class Node(ABC):
    @abstractmethod
    def accept(self, visitor: Visitor) -> str: ...

class Num(Node):
    def __init__(self, value: int) -> None:
        self.value = value

    def accept(self, visitor: Visitor) -> str:
        return visitor.visit_num(self)

class Add(Node):
    def __init__(self, left: Node, right: Node) -> None:
        self.left = left
        self.right = right

    def accept(self, visitor: Visitor) -> str:
        return visitor.visit_add(self)

class Visitor(ABC):
    @abstractmethod
    def visit_num(self, node: Num) -> str: ...

    @abstractmethod
    def visit_add(self, node: Add) -> str: ...

class Show(Visitor):
    def visit_num(self, node: Num) -> str:
        return str(node.value)

    def visit_add(self, node: Add) -> str:
        return f"({node.left.accept(self)} + {node.right.accept(self)})"

if __name__ == "__main__":
    print(Add(Num(1), Add(Num(2), Num(3))).accept(Show()))
