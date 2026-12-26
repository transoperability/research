"""Independent arithmetic check of the package's Theorem 2 (pointwise cutoff
3n(n-1)(n-2) for n >= 5, 3n^3 for n >= 3), built on Han's proof of
Theorem 2.4 and Lemmas 2.5-2.7 of arXiv:2612.40990v1.

Per-label degrees are rebuilt here from the tests themselves (not copied from
the package):
  Lemma 2.5: each representative label <= n-1, each other label r-1.
  Lemma 2.6 (three summands): one test per ordered pair inequivalent to the
    reference (<= r(r-1)-1). A test is a binomial q_j q_0^2 - lam q_u1 q_u2 q_u3
    (j >= 2) or a single q_j. q_j has degree m-j in w1, j in w2, 1 in w_i (i>=3).
    So per test: w1 <= 3m-2, w2 <= m, w_i <= 3; total <= 6m.
  Lemma 2.7: r-3 linear forms in C_3 (w1 m, w2 1, w3 2, others 1 each) and
    (r-3)(r-4) forms of multidegree 1 in w1, w2, w3, w_i.
Conditions (Han's padding): delta_i <= d for all i, and tau <= (n-2a) d for each
class size a < n/2 with r <= n-a+1. need(n) = least d meeting both, over all r, a.
Also re-derives Han's own 4n^3 from his formula as a control, and reports where
the cutoff is set by the per-label condition vs the pairing condition.
"""
import sys

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 400


def label_degrees(n, r, k):
    """per-label maxima (w1, w2, w3, w_i i in 4..r) and total, k summands."""
    m = r - 2
    T = r * (r - 1) - 1
    L5 = n - 1
    w1 = L5 + (k * m - 2) * T + m * (r - 3) + (r - 3) * (r - 4)
    w2 = L5 + m * T + (r - 3) + (r - 3) * (r - 4)
    w3 = L5 + k * T + 2 * (r - 3) + (r - 3) * (r - 4)
    wi = L5 + k * T + (r - 3) + (r - 4)
    tau = (2 * n - r) * (r - 1) + 2 * k * m * T + 2 * (r - 1) * (r - 3) + 4 * (r - 3) * (r - 4)
    return max(w1, w2, w3, wi), tau


def need(n, k):
    best = 2  # two-direction case
    arg = None
    for r in range(3, n + 1):
        lab, tau = label_degrees(n, r, k)
        for a in range(1, (n - 1) // 2 + 1):
            if r > n - a + 1:
                continue
            pair = -(-tau // (n - 2 * a))
            v = max(lab, pair)
            if v > best:
                best = v
                arg = (r, a, "label" if lab >= pair else "pairing")
    return best, arg


def D(n):
    return 3 * n ** 3 if n < 5 else 3 * n * (n - 1) * (n - 2)


def han_tau(n, r):
    return (2 * n - r) * (r - 1) + 8 * (r - 2) * r * (r - 1) + 2 * (r - 1) * (r - 3) + 4 * (r - 3) * (r - 4)


def main():
    ok = True
    rows = []
    for n in range(3, NMAX + 1):
        nd, arg = need(n, 3)
        if nd > D(n) or nd > 3 * n ** 3:
            print("FAIL n=%d need=%d D=%d" % (n, nd, D(n)))
            ok = False
        # Han control: tau <= 8n^3 and tau/2 <= 4n^3 with his count r(r-1)
        for r in range(3, n + 1):
            if han_tau(n, r) > 8 * n ** 3:
                print("HAN_CONTROL_FAIL n=%d r=%d" % (n, r))
                ok = False
        if n in (3, 4, 5, 6, 7, 8, 9, 10, 20, 50, 80, 100, 200, NMAX):
            rows.append((n, nd, arg, D(n), 4 * n ** 3, need(n, 4)[0]))
    print("n | need(3 summands) | binding (r,a,kind) | package D_n | Han 4n^3 | need(4 summands, same accounting)")
    for row in rows:
        print("%d | %d | %s | %d | %d | %d" % row)
    print("ratio need/n^3 at n=%d: %.5f (3 summands), %.5f (4 summands)" % (
        NMAX, need(NMAX, 3)[0] / NMAX ** 3, need(NMAX, 4)[0] / NMAX ** 3))
    print("STATUS=%s (n=3..%d)" % ("PASS" if ok else "FAIL", NMAX))
    return ok


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
