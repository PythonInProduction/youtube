import ast

class CountOps(ast.NodeVisitor):
    def __init__(self) -> None:
        self.ops = 0

    def visit_BinOp(self, node: ast.BinOp) -> None:
        self.ops += 1
        self.generic_visit(node)

if __name__ == "__main__":
    tree = ast.parse("1 + 2 * x")
    counter = CountOps()
    counter.visit(tree)
    print(counter.ops)
    print(ast.dump(tree.body[0].value, annotate_fields=False))
