#!/usr/bin/env python3
"""Independent verifier for FOURIER_VL_BOUND (Tymoczko & Yust, MCM 2019, §3)."""
import cmath, json, math, pathlib, sys
from itertools import combinations

ROOT = pathlib.Path(__file__).resolve().parent.parent

def load_witnesses():
    for rel in ("witnesses/musica_fourier_witnesses.json", "scratch/musica_fourier_witnesses.json"):
        p = ROOT / rel
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    raise FileNotFoundError("musica_fourier_witnesses.json not found")

def eval_chord(pts, O=12.0, steps=1200):
    n = len(pts)
    red = O / n
    xs = sorted(x % O for x in pts)
    d = [(xs[(j + 1) % n] - xs[j]) % O / red for j in range(n)]
    d[-1] = n - sum(d[:-1])
    a0 = [sum(d[:j]) for j in range(n)]
    w = [dj - 1.0 for dj in d]
    ang = 0.0
    zp = sum(cmath.exp(2j * math.pi * a0[j]) for j in range(n))
    min_r = abs(zp)
    hit = min_r < 1e-7
    max_arc = 0.0
    for s in range(steps + 1):
        t = s / steps
        angs = sorted((a0[j] + t * w[j]) % 1.0 for j in range(n))
        gaps = [angs[(j + 1) % n] - angs[j] if j + 1 < n else 1.0 - angs[-1] + angs[0] for j in range(n)]
        span = 1.0 - max(gaps)
        if span > max_arc:
            max_arc = span
        z = sum(cmath.exp(2j * math.pi * (a0[j] + t * w[j])) for j in range(n))
        r = abs(z)
        if r < min_r:
            min_r = r
        if r < 1e-7:
            hit = True
        elif s > 0 and not hit:
            ang += cmath.phase(z / zp)
        zp = z
    l2sq = sum((x - 1.0) ** 2 for x in d)
    return l2sq, max_arc, min_r, hit, (None if hit else round(ang / (2 * math.pi)))

def main():
    data = load_witnesses()

    # 1. Verify all 12 12-TET trichords from scratch
    tri12 = data["trichords_12tet"]
    assert len(tri12) == 12
    w0_12 = 0; wnz_12 = 0
    by_sc12 = {}
    for entry in tri12:
        l2sq, max_arc, min_r, hit, w = eval_chord(entry["pc_set"], 12.0)
        assert not hit and w == entry["winding"]
        assert abs(l2sq - entry["L2_sq"]) < 1e-6
        assert abs(min_r - entry["min_abs_Z"]) < 1e-4
        if w == 0: w0_12 += 1
        else: wnz_12 += 1
        by_sc12[tuple(entry["pc_set"])] = (w, l2sq, max_arc, min_r)
    assert (w0_12, wnz_12) == (8, 4)
    # Tymoczko-Yust mystery chords: (0,1,5) & (0,2,5) & (0,1,6) leave half-plane (>0.5) yet keep w=0!
    assert by_sc12[(0, 1, 5)][0] == 0 and by_sc12[(0, 1, 5)][2] > 0.5
    assert by_sc12[(0, 2, 5)][0] == 0 and by_sc12[(0, 2, 5)][2] > 0.5
    assert by_sc12[(0, 1, 6)][0] == 0 and by_sc12[(0, 1, 6)][2] > 0.5
    assert by_sc12[(0, 2, 4)][0] == 1 and by_sc12[(0, 1, 4)][0] == 1

    # 2. Verify Tymoczko-Yust 18-TET deformation + non-monotonicity vs (0,1,5)
    ty18 = eval_chord((0, 16 / 3, 6), 12.0)
    assert ty18[4] == -1
    assert abs(ty18[0] - 19 / 18) < 1e-9
    assert abs(by_sc12[(0, 1, 5)][1] - 9 / 8) < 1e-9
    assert by_sc12[(0, 1, 5)][1] > ty18[0]  # 9/8 > 19/18: more uneven chord stays w=0!

    # 3. Verify all 27 18-TET trichords from scratch
    tri18 = data["trichords_18tet"]
    assert len(tri18) == 27
    w0_18 = 0; wnz_18 = 0; nd_18 = 0
    for entry in tri18:
        l2sq, max_arc, min_r, hit, w = eval_chord(entry["pc_set_18tet"], 18.0)
        assert hit == entry["hits_node"] and w == entry["winding"]
        if hit: nd_18 += 1
        elif w == 0: w0_18 += 1
        else: wnz_18 += 1
    assert (w0_18, wnz_18, nd_18) == (15, 9, 3)

    # 4. Verify all nodal samples along Gamma_1, Gamma_2, Gamma_3 vanish identically and satisfy L2^2 >= 2/3
    min_nodal = 1e9
    for bname, samples in data["nodal_curve_samples"].items():
        assert len(samples) >= 2
        for s in samples:
            p, q = s["p"], s["q"]
            t = p / q
            d = s["d"]
            assert abs(sum(d) - 3.0) < 1e-12
            l2sq = sum((x - 1.0) ** 2 for x in d)
            assert l2sq >= 2 / 3 - 1e-12
            if l2sq < min_nodal:
                min_nodal = l2sq
            z = sum(cmath.exp(2j * math.pi * ((0 if j == 0 else (d[0] if j == 1 else d[0] + d[1])) + t * (d[j] - 1.0))) for j in range(3))
            assert abs(z) < 1e-12, f"Nonzero on {bname} t={t}: {abs(z)}"
    assert abs(min_nodal - 2 / 3) < 1e-12

    # 5. Verify all 29 12-TET tetrachords
    tet12 = data["tetrachords_12tet"]
    assert len(tet12) == 29
    w0_4 = 0; wnz_4 = 0; nd_4 = 0
    for entry in tet12:
        l2sq, max_arc, min_r, hit, w = eval_chord(entry["pc_set"], 12.0)
        assert hit == entry["hits_node"] and w == entry["winding"]
        if hit: nd_4 += 1
        elif w == 0: w0_4 += 1
        else: wnz_4 += 1
    assert (w0_4, wnz_4, nd_4) == (15, 3, 11)

    print(f"ALL_VERIFIED tri12={w0_12}+{wnz_12} tri18={w0_18}+{wnz_18}+{nd_18}nodes tet12={w0_4}+{wnz_4}+{nd_4}nodes min_nodal_L2sq={min_nodal:.6f}")

if __name__ == "__main__":
    main()
