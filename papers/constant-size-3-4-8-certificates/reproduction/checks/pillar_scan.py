"""Independent float scan of the strict-relay constraint set (built from the authors'
docs/three_quarter_certificate.tex: Def. carrier, Lemma attainers, Lemma strict relays), not from
the verifier code. Pillar II gap for V_a <= Vmax, Pillar III Steps 1-2, Step 3 feasibility.
Numerical evidence only (fixed seed)."""
import random, math
random.seed(20261226)

def relay(A, V, q, dl):
    """Return (w_min, w_max, ok) for a strict relay a->s at parent data A,V, envelope q, delta_s=dl."""
    d = 1 - A; D = 3 * d; B = 4 * A - 3; lam = V + d
    if not (A > 0.75 and A <= 1): return None
    if not (V >= 0.5 or d <= V * (1 - V) + 1e-15): return None          # strong credit
    if not (1 <= q < 3): return None
    root = (d == 0 and V == 0)
    if not (q >= 4/3 or A >= 33/40 or lam >= D or root): return None     # Lemma strict relays hypotheses
    if dl < 0 or A - dl <= 0.75: return None                             # g_s > 3/4
    theta = 2 * A - 3 * B / q
    wmin = (q * dl + lam + D) / (3 - q)                                  # b >= lambda_a
    wmax = (theta + q * dl + D) / (4 - q)                                # v_s < theta
    if wmin >= wmax: return None
    if wmin > A - dl: return None                                        # r_a(s) >= 0
    v = (4 - q) * wmin - q * dl - D
    if v + dl >= 3 * (A - dl): return None                               # s active
    return wmin, wmax, v

def gap2(A, V, q, dl):
    r = relay(A, V, q, dl)
    if r is None: return None
    wmin = r[0]
    ua = math.sqrt(4 * A - 3); us = math.sqrt(4 * (A - dl) - 3)
    return wmin - (5 - ua * ua - 2 * ua - 2 * us) / 4

def sample(Vmax, Vmin=0.0):
    V = random.uniform(Vmin, Vmax)
    dmax = min(0.25, V * (1 - V)) if V < 0.5 else 0.25
    d = random.uniform(0, dmax) if random.random() < 0.9 else dmax
    A = 1 - d
    q = random.uniform(1, 3)
    dl = random.uniform(0, A - 0.75)
    return A, V, q, dl

def minimize(f, Vmax, Vmin=0.0, N=400000):
    best = None
    for _ in range(N):
        x = sample(Vmax, Vmin)
        g = f(*x)
        if g is None: continue
        if best is None or g < best[0]: best = (g, x)
    # local refinement
    g0, x0 = best
    step = [0.01, 0.01, 0.05, 0.01]
    for it in range(60000):
        sc = 0.999 ** it
        A, V, q, dl = x0
        xn = (A + random.gauss(0, step[0] * sc), min(Vmax, max(Vmin, V + random.gauss(0, step[1] * sc))),
              q + random.gauss(0, step[2] * sc), max(0.0, dl + random.gauss(0, step[3] * sc)))
        g = f(*xn)
        if g is not None and g < g0: g0, x0 = g, xn
    return g0, x0

if __name__ == "__main__":
    for Vm in (0.10, 0.105, 0.11, 0.12):
        g, x = minimize(gap2, Vm)
        print("PillarII Vmax=%.3f  min(w_min - RHS)=%.3e at A=%.6f V=%.6f q=%.6f delta=%.6f" % ((Vm, g) + x))
    # Pillar III: V_s - d_s with w=w_min
    def s1(A, V, q, dl):
        r = relay(A, V, q, dl)
        if r is None: return None
        return (V + r[0] - (1 - A) - dl) - 0.17
    g, x = minimize(s1, 0.6, 0.10); print("Step1 (V_a>=0.10): min(V_s-d_s-0.17)=%.3e at %s" % (g, x))
    def s2(A, V, q, dl):
        if V < 0.17 + (1 - A): return None
        r = relay(A, V, q, dl)
        if r is None: return None
        return (V + r[0] - (1 - A) - dl) - 0.30
    g, x = minimize(s2, 1.0, 0.17); print("Step2 (V_a>=0.17+d): min(V_s-d_s-0.30)=%s" % ((g, x),))
    cnt = 0; tot = 0
    for _ in range(2000000):
        A, V, q, dl = sample(1.5, 0.30)
        if V < 0.30 + (1 - A): continue
        tot += 1
        if relay(A, V, q, dl) is not None: cnt += 1
    print("Step3 (V_a>=0.30+d): feasible relays found %d of %d samples" % (cnt, tot))
