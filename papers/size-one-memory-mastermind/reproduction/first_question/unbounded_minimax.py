"""Exact minimax with unbounded memory, black-white Mastermind, 4 pegs, 4 colours.
For each opening class, can some strategy (any memory) find every secret within 4 questions,
the final question counted? Standard library only; runs in under a second."""
import functools
import itertools

P, C = 4, 4
codes = list(itertools.product(range(C), repeat=P))

def score(x, y):
    black = sum(a == b for a, b in zip(x, y))
    common = sum(min(x.count(k), y.count(k)) for k in range(C))
    return black, common - black

F = [[score(x, y) for y in codes] for x in codes]

@functools.lru_cache(maxsize=None)
def win(S, k):
    """Some strategy finds every secret of S within k questions."""
    if len(S) == 1:
        return k >= 1
    if k <= 1:
        return False
    for q in range(len(codes)):
        parts = {}
        for s in S:
            parts.setdefault(F[q][s], []).append(s)
        if len(parts) == 1 and q not in S:
            continue
        if all(a == (P, 0) or win(frozenset(part), k - 1) for a, part in parts.items()):
            return True
    return False

everything = frozenset(range(len(codes)))
for first in [(0, 0, 1, 2), (0, 1, 2, 3), (0, 0, 1, 1), (0, 0, 0, 1), (0, 0, 0, 0)]:
    q = codes.index(first)
    parts = {}
    for s in everything:
        parts.setdefault(F[q][s], []).append(s)
    ok = all(a == (P, 0) or win(frozenset(part), 3) for a, part in parts.items())
    label = "".join(str(x + 1) for x in first)
    print(f"first question {label}: a win within 4 exists with unbounded memory: {ok}")
