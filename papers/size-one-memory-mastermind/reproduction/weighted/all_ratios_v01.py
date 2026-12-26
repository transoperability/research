"""Check simultaneous lower bounds on the two smaller boards."""

from audit_v01 import PosteriorGraph


for pegs, opening_optimum in ((2, 34), (3, 118)):
    board = PosteriorGraph(pegs, "012")
    heavy = frozenset(word for word in board.words if word[0] != "0")
    uniform = dict.fromkeys(board.words, 1)
    biased = {word: 1 + (word in heavy) for word in board.words}
    best = board.evaluate((board.full, heavy), (uniform, biased))
    optimal_value, optimal_openings = board.show(board.full, 1, f"board {pegs}x3")
    u, v = best[board.full][0], best[heavy][0]
    print(f"U_min={u}, V_min={v}, min(U+V)={optimal_value}, separate sum={u + v}")
    assert optimal_value == opening_optimum
    if u + v == optimal_value:
        assert all(word[0] != "0" for word in optimal_openings)
        print("All strict ratios have these same optimal openings.")
    else:
        print("Separate lower bounds do not establish ratio invariance.")
