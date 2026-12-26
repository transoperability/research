# Independent checker: reads only a strategy JSON. Recomputes pegs by direct counting, no shared code.
# Plays every secret: the next question depends only on (current question, its answer). Reports worst case.
import json, sys, itertools
def _unique(pairs):
    keys = [key for key, _ in pairs]
    if len(keys) != len(set(keys)): sys.exit("FAIL duplicate key in table")
    return dict(pairs)
d = json.load(open(sys.argv[1]), object_pairs_hook=_unique); p, c, kind, k = d["p"], d["c"], d["kind"], d["k"]
codes = list(itertools.product(range(c), repeat=p))
def pegs(guess, secret):
    black = sum(1 for i in range(p) if guess[i] == secret[i])
    common = sum(min(guess.count(col), secret.count(col)) for col in range(c))
    return black, common - black
def ans_index(b, w): return b if kind == "b" else b * (p + 1) + w
first = codes.index(tuple(int(ch) for ch in d["first"]))
tab = {tuple(map(int, key.split("|"))): v for key, v in d["table"].items()}
if len(tab) != len(d["table"]): sys.exit("FAIL two keys name the same (question, answer)")
nans = p + 1 if kind == "b" else (p + 1) ** 2
if not all(0 <= q < len(codes) and 0 <= a < nans and isinstance(v, int) and 0 <= v < len(codes) for (q, a), v in tab.items()): sys.exit("FAIL index out of range")
worst, hist = 0, {}
for si, secret in enumerate(codes):
    qi, steps = first, 1
    while True:
        b, w = pegs(codes[qi], secret)
        if b == p: break
        qi = tab[(qi, ans_index(b, w))]; steps += 1
        if steps > k: sys.exit(f"FAIL secret {secret} exceeds {k}")
    worst = max(worst, steps); hist[steps] = hist.get(steps, 0) + 1
print(f"{sys.argv[1]}: {len(codes)} secrets, worst={worst} (k={k}), distribution={dict(sorted(hist.items()))}, avg={sum(s*n for s,n in hist.items())/len(codes):.4f}")
