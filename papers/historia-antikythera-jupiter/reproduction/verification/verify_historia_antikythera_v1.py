#!/usr/bin/env python3
"""Independent verifier for ANTIKYTHERA_JUPITER (`1 <= Pi, Y < 5000`, `12 <= g <= 99`)."""
import json, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

def load_witnesses():
    for rel in ("witnesses/antikythera_jupiter_witnesses.json", "scratch/antikythera_jupiter_witnesses.json"):
        p = ROOT / rel
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
    raise FileNotFoundError("antikythera_jupiter_witnesses.json not found")

def factorize(n):
    f = []; d = 2
    while d * d <= n:
        while n % d == 0: f.append(d); n //= d
        d += 1
    if n > 1: f.append(n)
    return f

def four_gear_realizations(Pi, Y, g_min=12, g_max=99, fixed_gear=None):
    g = math.gcd(Pi, Y); p0, y0 = Pi // g, Y // g; out = []
    gfs = [fixed_gear] if fixed_gear is not None else range(g_min, g_max + 1)
    for gf in gfs:
        d = math.gcd(gf, p0); p1 = p0 // d; a = gf // d
        for gs in range(((g_min + p1 - 1) // p1) * p1, g_max + 1, p1):
            k = gs // p1; prod_y = a * k * y0
            for g1 in range(max(g_min, (prod_y + g_max - 1) // g_max), int(math.isqrt(prod_y)) + 1):
                if prod_y % g1 == 0:
                    g2 = prod_y // g1
                    if g_min <= g2 <= g_max:
                        assert gf * gs * Y == Pi * g1 * g2
                        out.append([gf, gs, g1, g2])
    return out

def main():
    data = load_witnesses()
    psyn_table = {"Mercury": 0.317246, "Venus": 1.598654, "Mars": 2.135312, "Jupiter": 1.092066, "Saturn": 1.035141}

    # 1. Independently verify all Table S5 & S6 counts (< 1600, |eps_y| < 0.01, primes < 100)
    expected_counts = {"Mercury": 17, "Venus": 17, "Mars": 14, "Jupiter": 15, "Saturn": 19}
    for pl, psyn in psyn_table.items():
        found = []
        for Pi in range(1, 1600):
            Ye = Pi * psyn
            for Y in (int(math.floor(Ye)), int(math.ceil(Ye))):
                if 1 <= Y < 1600:
                    ey = 360.0 * (psyn - Y / Pi) / psyn
                    if abs(ey) < 0.01 and max(factorize(Pi)) < 100 and max(factorize(Y)) < 100:
                        found.append((Pi, Y))
        assert len(found) == expected_counts[pl]
        assert [(r["Pi"], r["Y"]) for r in data["tables_s5_s6_lt1600"][pl]] == found

    # 2. Verify FCI anchors (289,462)-(1513,480) gcd=17 and (427,442)-(133,284) gcd=7
    assert math.gcd(289, 1513) == 17 and math.gcd(427, 133) == 7

    # 3. Verify all 11 common fixed gears gf in [12..99] for Saturn (427,442) & Mars (133,284)
    sat_gf = {r[0] for r in four_gear_realizations(427, 442)}
    mar_gf = {r[0] for r in four_gear_realizations(133, 284)}
    common_gf = sorted(sat_gf & mar_gf)
    assert common_gf == [14, 21, 28, 35, 42, 49, 56, 63, 70, 84, 98]
    assert common_gf == data["saturn_mars_common_fixed_gears_12_99"]

    # 4. Exhaustively test ALL coprime Jupiter candidates with 1 <= Pi, Y < 5000, |eps_y| < 0.01
    cands_5000 = []
    shared_mars_winners = []
    for Pi in range(1, 5000):
        Ye = Pi * psyn_table["Jupiter"]
        for Y in (int(math.floor(Ye)), int(math.ceil(Ye))):
            if 1 <= Y < 5000 and math.gcd(Pi, Y) == 1:
                ey = 360.0 * (psyn_table["Jupiter"] - Y / Pi) / psyn_table["Jupiter"]
                if abs(ey) < 0.01 and max(factorize(Pi)) < 100 and max(factorize(Y)) < 100:
                    cands_5000.append((Pi, Y))
                    for gf in common_gf:
                        jr = four_gear_realizations(Pi, Y, fixed_gear=gf)
                        if jr:
                            myg = {g for r in four_gear_realizations(133, 284, fixed_gear=gf) for g in (r[2], r[3])}
                            sy = [r for r in jr if set((r[2], r[3])) & myg]
                            if sy:
                                shared_mars_winners.append((Pi, Y, gf, sy))

    assert len(cands_5000) == len(data["jupiter_coprime_lt5000_candidates"]) == 42
    # Assert ONLY (315, 344) shares a Mars year gear across ALL 11 valid fixed gears and ALL Pi, Y < 5000!
    assert {w[:2] for w in shared_mars_winners} == {(315, 344)}
    assert len({w[2] for w in shared_mars_winners}) == 11
    # Explicitly verify (847, 925) has 0 fixed-gear overlaps with Saturn+Mars, and (1162, 1269) has 0 Mars year-gear overlaps:
    for rec in data["jupiter_coprime_lt5000_candidates"]:
        if (rec["Pi"], rec["Y"]) == (847, 925):
            assert rec["shared_gf_solutions"] == {}
        if (rec["Pi"], rec["Y"]) == (1162, 1269):
            assert list(rec["shared_gf_solutions"].keys()) == ["14", "28", "42", "56", "84"]
            assert all(v["shared_mars_year"] == [] for v in rec["shared_gf_solutions"].values())
    # Canonical Freeth witness check:
    assert 56 * 45 * 344 == 315 * 43 * 64
    assert 56 * 38 * 284 == 133 * 64 * 71
    assert 56 * 61 * 442 == 427 * 52 * 68

    print(f"ALL_VERIFIED tables_s5s6=17+17+14+15+19 cands_lt5000={len(cands_5000)} unique_shared_mars=(315,344) common_gf=11")

if __name__ == "__main__":
    main()
