"""Machine check of hand Lemma G part (i): for every sem extension E of an irreflexive AF, the restriction of F to A minus range(E) has no nonempty admissible set.
Random irreflexive AFs n=5..9, exact pure Python. Negative control: a non-maximal-range admissible set does violate it somewhere."""
import random, time
t0 = time.time(); random.seed(7); bad = 0; tested = 0; neg_hit = 0
def analyse(n, out):
    def att(S): q = 0; [q := q | out[x] for x in range(n) if S >> x & 1]; return q
    CF = [S for S in range(1 << n) if not att(S) & S]
    A = [S for S in CF if all(not (S & out[y]) or (att(S) >> y & 1) for y in range(n))]
    R = {S: S | att(S) for S in A}; rs = set(R.values()); mx = {q for q in rs if not any(p != q and p & q == q for p in rs)}
    return A, R, mx
def reduct_has_adm(n, out, keep):  # nonempty admissible set inside keep, attacks restricted to keep
    o2 = [out[i] & keep if keep >> i & 1 else 0 for i in range(n)]
    def att(S): q = 0; [q := q | o2[x] for x in range(n) if S >> x & 1]; return q
    T = keep
    while True:  # enumerate subsets of keep
        if T:
            if not att(T) & T and all(not (T & o2[y]) or (att(T) >> y & 1) for y in range(n) if keep >> y & 1): return True
        if T == 0: return False
        T = (T - 1) & keep
while time.time() - t0 < 40:
    n = random.randint(5, 9); p = random.choice((0.15, 0.25, 0.35))
    out = [sum(1 << j for j in range(n) if j != i and random.random() < p) for i in range(n)]
    A, R, mx = analyse(n, out); full = (1 << n) - 1
    for S in A:
        keep = full & ~R[S]
        has = reduct_has_adm(n, out, keep)
        if R[S] in mx:
            tested += 1; bad += has
        elif has: neg_hit += 1
print(f'sem extensions tested {tested}, violations {bad}; non-sem admissible sets with nonempty reduct-admissible (neg control) {neg_hit}; t={time.time()-t0:.1f}s')
print('LEMMA_G_i', 'PASS' if bad == 0 and tested > 1000 else 'FAIL', '| NEG', 'PASS' if neg_hit > 0 else 'FAIL')
