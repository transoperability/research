"""Verifies the W_n gap (n - 6) for 6 <= n <= 2000, 3 <= k <= n//2 (996,004 cases)
and the leaf-at-j boundary formula (j-1)n - 2(j^2 - 1) for 3 <= k <= 41, 2k <= n <= 200.

CLI:    no args     -> full verification (exit 0 on PASS)
        --negative  -> mutates n=6, k=3 expected gap (exit 1)
        unknown arg -> exit 2
Standard library only; integers only; no files read or written.
"""

import sys


def trans_path(n):
    return sorted(i * (i + 1) // 2 + (n - 1 - i) * (n - i) // 2 for i in range(n))


def trans_leaf_at(n, j):
    """P_{n-1} with a leaf attached at 1-indexed vertex j (0-indexed pos = j - 1)."""
    m = n - 1
    pos = j - 1
    t = [i * (i + 1) // 2 + (m - 1 - i) * (m - i) // 2 + abs(i - pos) + 1 for i in range(m)]
    t.append(sum(abs(i - pos) + 1 for i in range(m)))
    return sorted(t)


def dk(ts, k):
    return sum(ts[-k:]) - sum(ts[:k])


def main():
    neg = False
    if len(sys.argv) == 1:
        pass
    elif len(sys.argv) == 2 and sys.argv[1] == "--negative":
        neg = True
    else:
        arg = sys.argv[1] if len(sys.argv) > 1 else ""
        print(f"UNKNOWN_ARG={arg}", file=sys.stderr)
        raise SystemExit(2)

    # 1. W_n (j = 2) gap check: 6 <= n <= 2000, 3 <= k <= n // 2
    cases = 0
    for n in range(6, 2001):
        p = trans_path(n)
        w = trans_leaf_at(n, 2)
        pref_p = [0]
        pref_w = [0]
        for x in p:
            pref_p.append(pref_p[-1] + x)
        for x in w:
            pref_w.append(pref_w[-1] + x)
        for k in range(3, n // 2 + 1):
            cases += 1
            expected = (n - 5) if (neg and n == 6 and k == 3) else (n - 6)
            dp = (pref_p[n] - pref_p[n - k]) - pref_p[k]
            dw = (pref_w[n] - pref_w[n - k]) - pref_w[k]
            if dp - dw != expected:
                print(f"FAIL W_n n={n} k={k}: actual={dp - dw} expected={expected}", file=sys.stderr)
                raise SystemExit(1)

    # 2. Leaf-at-j boundary check: 3 <= k <= 41, 2k <= n <= 200
    leaf_cases = 0
    boundary_fails = 0
    for k in range(3, 42):
        jmax = (k + 1) // 2
        for n in range(2 * k, 201):
            p = trans_path(n)
            dp = dk(p, k)
            for j in range(2, jmax + 1):
                leaf_cases += 1
                dj = dk(trans_leaf_at(n, j), k)
                formula = (j - 1) * n - 2 * (j * j - 1)
                if dp - dj != formula:
                    print(f"FAIL leaf k={k} n={n} j={j}: actual={dp - dj} formula={formula}", file=sys.stderr)
                    raise SystemExit(1)
            j_out = jmax + 1
            dj_out = dk(trans_leaf_at(n, j_out), k)
            formula_out = (j_out - 1) * n - 2 * (j_out * j_out - 1)
            if dp - dj_out != formula_out:
                boundary_fails += 1
            else:
                if not (k % 2 == 1 and n == 2 * k + 4):
                    print(f"FAIL boundary coincidence k={k} n={n}", file=sys.stderr)
                    raise SystemExit(1)

    print(f"W_WITNESS_PASS cases={cases} leaf_cases={leaf_cases} boundary_fails={boundary_fails}", flush=True)


if __name__ == "__main__":
    main()
