"""Exact minimax read costs on all eight states. Python 3.10+, no dependencies."""
from functools import cache
from itertools import product

STATES = tuple(product((0, 1), repeat=3))
A = [(3, lambda x, y, z: x), (3, lambda x, y, z: y)]
B = [(3, lambda x, y, z: z), (1, lambda x, y, z: x ^ z), (1, lambda x, y, z: y ^ z)]


def cost(tests, target):
    @cache
    def visit(states):
        if len({target(*s) for s in states}) == 1:
            return 0
        best = float("inf")
        for price, test in tests:
            groups = tuple(tuple(s for s in states if test(*s) == bit) for bit in (0, 1))
            if all(groups):  # a constant reading cannot help at this node
                best = min(best, price + max(visit(g) for g in groups))
        return best
    return visit(STATES)


if __name__ == "__main__":
    for name, goal, expected in [
        ("x", lambda x, y, z: x, (3, 4)),
        ("y", lambda x, y, z: y, (3, 4)),
        ("(x,y)", lambda x, y, z: (x, y), (6, 5)),
    ]:
        pair = cost(A, goal), cost(B, goal)
        assert pair == expected
        print(name, "A =", pair[0], "B =", pair[1])
