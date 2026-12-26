"""Check, on the archived tables, the facts that the induction step of the supplement (Section 7) uses.

For each c = 6..17, compare the c-colour table with the (c-1)-colour table (c-1 = 5 is seed5.json):
  1. Transplant: there are four coordinate bijections pi_k from the old colours {0..c-2} onto the new
     positive colours {1..c-1} such that the new instruction after 0000 scores 0 is pi(old first question)
     and every old instruction (q, a) -> q' appears in the new table as (pi(q), a) -> pi(q').
  2. Diagonal probes: every Q_j = (j+1, j, j, j), j = 1..c-2, has an instruction in the new table and its
     preimage pi^{-1}(Q_j) has none in the old table (it was free).
  3. No other positive question: the all-positive questions with an instruction in the new table are exactly
     pi(old questions with an instruction) together with Q_1..Q_{c-2}.
  4. Among the words 000x only 0000 and 0001 have an instruction.
  5. Schedule (Section 7): starting from axes.json, at step n = c-1 the ordered anti-diagonal r+s = n-1 has at
     most one occupied cell, the newest column's cell is free and goes to Q_1, the other kept cells go to the
     remaining Q_j, exactly one cell is discarded; rows and columns are then carried by the bijections.
Standard library only; does not import verify.py."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

def load(name):
    d = json.loads((HERE / name).read_text())
    c = d["c"]
    table = {}
    for key, nxt in d["table"].items():
        q, a = map(int, key.split("|"))
        table[(q, a)] = nxt
    return c, int(d["first"], c) if isinstance(d["first"], str) else d["first"], table

def digits(q, c):
    return tuple((q // c ** (3 - k)) % c for k in range(4))

def number(w, c):
    return sum(x * c ** (3 - k) for k, x in enumerate(w))

def fail(msg):
    sys.exit("FAIL " + msg)

def check(c):
    oc, ofirst, old = load("seed5.json" if c == 6 else f"tables/strategy_{c - 1}.json")
    nc, nfirst, new = load(f"tables/strategy_{c}.json")
    assert oc == c - 1 and nc == c and nfirst == 0
    pi = [dict() for _ in range(4)]
    def bind(old_word, new_word):
        for k in range(4):
            x, y = old_word[k], new_word[k]
            if pi[k].setdefault(x, y) != y:
                fail(f"c={c}: coordinate {k} maps {x} to two colours")
    if (0, 0) not in new:
        fail(f"c={c}: no instruction after 0000 scores 0")
    bind(digits(ofirst, oc), digits(new[(0, 0)], nc))
    changed = True
    while changed:                      # propagate the bijection along the old transitions
        changed = False
        for (q, a), q2 in old.items():
            w = digits(q, oc)
            if all(w[k] in pi[k] for k in range(4)):
                image = number(tuple(pi[k][w[k]] for k in range(4)), nc)
                if (image, a) not in new:
                    fail(f"c={c}: old instruction {w}|{a} has no image")
                before = sum(map(len, pi))
                bind(digits(q2, oc), digits(new[(image, a)], nc))
                changed |= sum(map(len, pi)) != before
    for k in range(4):
        if sorted(pi[k]) != list(range(c - 1)) or sorted(pi[k].values()) != list(range(1, c)):
            fail(f"c={c}: coordinate {k} is not a bijection onto 1..{c - 1}")
    image = lambda w: number(tuple(pi[k][w[k]] for k in range(4)), nc)
    inverse = [{y: x for x, y in pi[k].items()} for k in range(4)]
    for (q, a), q2 in old.items():      # 1. every old instruction reappears, relabelled
        if new.get((image(digits(q, oc)), a)) != image(digits(q2, oc)):
            fail(f"c={c}: instruction {digits(q, oc)}|{a} is not transplanted")
    old_live = {q for q, _ in old}
    new_live = {q for q, _ in new}
    probes = {number((j + 1, j, j, j), nc) for j in range(1, c - 1)}
    for p in probes:                    # 2. the Q_j are live now and were free before
        if p not in new_live:
            fail(f"c={c}: Q_j {digits(p, nc)} has no instruction")
        pre = number(tuple(inverse[k][x] for k, x in enumerate(digits(p, nc))), oc)
        if pre in old_live:
            fail(f"c={c}: Q_j {digits(p, nc)} is the image of a live old question")
    positive = {q for q in new_live if 0 not in digits(q, nc)}
    expected = {image(digits(q, oc)) for q in old_live} | probes
    if positive != expected:            # 3. nothing else positive
        fail(f"c={c}: {len(positive ^ expected)} positive questions differ from transplant + Q_j")
    zeros = {digits(q, nc) for q in new_live if digits(q, nc)[:3] == (0, 0, 0)}
    if zeros != {(0, 0, 0, 0), (0, 0, 0, 1)}:   # 4. only 0000 and 0001 among 000x
        fail(f"c={c}: live words 000x = {sorted(zeros)}")
    return len(old_live), len(positive), pi, {digits(q, oc) for q in old_live}, {digits(q, nc) for q in new_live}

def schedule_step(n, rows, cols, pi, old_live):
    """Supplement Section 7, step n (n colours -> n+1): the n cells with r+s = n-1 (row number r,
    column number s), taken in the order s = 0..n-1 with the newest column s = n-1 last.
    At most one is occupied (has an instruction in the old table) and the newest column's cell is free;
    the images of the n-1 kept cells are exactly the probes Q_1..Q_{n-1}, the newest column's cell going
    to Q_1. Then the rows and columns are replaced by their images and the birth row 000 and column 0
    receive number n."""
    cells = [(n - 1 - s, s) for s in range(n)]
    words = {cell: tuple(rows[cell[0]]) + (cols[cell[1]],) for cell in cells}
    used = [cell for cell in cells if words[cell] in old_live]
    if len(used) > 1 or (0, n - 1) in used:
        fail(f"step {n}: occupied diagonal cells {used}")
    img = lambda w: tuple(pi[k][w[k]] for k in range(4))
    probes = {(j + 1, j, j, j) for j in range(1, n)}
    if img(words[(0, n - 1)]) != (2, 1, 1, 1):
        fail(f"step {n}: the newest column's cell does not go to Q_1")
    kept = [cell for cell in cells if cell not in used]
    hits = [cell for cell in kept if img(words[cell]) in probes]
    discarded = [cell for cell in cells if img(words[cell]) not in probes]
    if len(discarded) != 1 or (used and discarded != used) or {img(words[c]) for c in hits} != probes:
        fail(f"step {n}: images of the diagonal are not Q_1..Q_{n-1} plus one discarded cell")
    rows = [tuple(pi[k][r[k]] for k in range(3)) for r in rows] + [(0, 0, 0)]
    cols = [pi[3][x] for x in cols] + [0]
    return rows, cols, discarded[0]

axes = json.loads((HERE / "axes.json").read_text())
rows, cols = [tuple(r) for r in axes["rows"]], list(axes["cols"])
for c in range(6, 18):
    o, p, pi, old_live, live_now = check(c)
    rows, cols, cut = schedule_step(c - 1, rows, cols, pi, old_live)
    taken = [r + (0,) for r in rows[:-1] if r + (0,) in live_now]   # new column meets old rows: must stay free
    if taken:
        fail(f"c={c}: new column contains occupied old rows: {taken}")
    print(f"c={c}: transplant exact under four bijections; {c - 2} probes Q_j were free; "
          f"positive live questions {p} = {o} + {c - 2}; 000x live = 0000, 0001; "
          f"step {c - 1}: diagonal r+s={c - 2} ordered, one cell discarded {cut}, newest column -> Q_1")
print("PASS induction invariants, the anti-diagonal schedule and the free new column on the archived tables, c = 6..17")
