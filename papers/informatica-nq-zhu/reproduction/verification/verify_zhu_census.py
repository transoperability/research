"""Read-only check of the recorded C census table and independent pure-Python witness replay."""

import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
WITNESS_PATH = os.path.join(os.path.dirname(HERE), "witnesses", "zhu_exact_out.txt")
ROW = re.compile(r"q=(\d+) d=(\d+) l=(\d+) n=(\d+) t=(\d+) : exact N=\s*(\d+)")

EXPECTED_RECORDED = {
    (3, 1, 3, 7, 3): 18,
    (3, 1, 3, 8, 3): 25,
    (3, 1, 3, 6, 4): 9,
    (3, 1, 3, 7, 4): 21,
    (3, 1, 3, 8, 4): 38,
    (4, 1, 3, 6, 4): 13,
    (4, 1, 3, 7, 4): 26,
    (3, 2, 3, 8, 3): 14,
    (3, 2, 3, 8, 4): 34,
}


def del_ball(word, t):
    """Exact t-deletion ball (subsequences of length len(word) - t) in pure Python."""
    keep = len(word) - t
    if keep < 0:
        return set()
    states = {""}
    for ch in word:
        nxt = set(states)
        for s in states:
            if len(s) < keep:
                nxt.add(s + ch)
        states = nxt
    return {s for s in states if len(s) == keep}


def common_ball_size(words, t):
    if not words:
        return 0
    inter = del_ball(words[0], t)
    for w in words[1:]:
        inter = inter & del_ball(w, t)
    return len(inter)


def min_hamming(words):
    best = len(words[0])
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            dist = sum(1 for a, b in zip(words[i], words[j]) if a != b)
            if dist < best:
                best = dist
    return best


def main():
    with open(WITNESS_PATH, "r", encoding="utf-8") as fh:
        text = fh.read()
    results = {}
    for row in ROW.findall(text):
        *parameters, maximum = map(int, row)
        key = tuple(parameters)
        if key in results:
            raise RuntimeError(f"Duplicate census row: {key}")
        results[key] = maximum

    for key, maximum in EXPECTED_RECORDED.items():
        if results.get(key) != maximum:
            raise RuntimeError(f"For {key} expected {maximum}; got {results.get(key)}")

    # Independent pure-Python verification of the q=4, d=1, l=3, n=8, t=4 witness (N=44)
    q4_witness = ("01230123", "01230132", "01230213")
    if min_hamming(q4_witness) < 1:
        raise RuntimeError("q=4 n=8 t=4 witness fails d >= 1")
    q4_size = common_ball_size(q4_witness, 4)
    if q4_size != 44:
        raise RuntimeError(f"For (4, 1, 3, 8, 4) expected 44; got {q4_size}")

    # Negative control: identical words exceed 44 (66 distinct subsequences > 44)
    neg_size = common_ball_size(("01230123", "01230123", "01230123"), 4)
    if neg_size != 66 or min_hamming(("01230123", "01230123", "01230123")) != 0:
        raise RuntimeError(f"Negative control failed: size={neg_size}")

    print(f"CENSUS VERIFIED: {len(EXPECTED_RECORDED)} recorded maxima + (4, 1, 3, 8, 4) witness N=44 (maximality by C census).")


if __name__ == "__main__":
    main()
