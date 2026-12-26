import csv
from fractions import Fraction as Q
from pathlib import Path


def require(condition, label):
    if not condition:
        raise SystemExit("FAIL " + label)


with Path(__file__).with_name("affinity.csv").open(newline="") as stream:
    observations = {int(r[0]): (Q(r[2])-Q(r[3]), Q(r[2])+Q(r[3])) for r in list(csv.reader(stream))[1:]}
require(sorted(observations) == [0, 10, 100, 250, 500, 1000, 4000], "sample")
limit = 1/(10/observations[10][1]-9/observations[0][0])
require(limit == Q(5311370, 4787) < observations[100][0], "convex secant")
fits = []
for salt, (low, high) in observations.items():
    value = Q(19815)/(1+Q("76.46")*(salt+Q("12.3"))/1000)
    if low <= value <= high:
        fits.append(salt)
    if salt == 10:
        require(7325 < value < 7326, "held-out prediction")
require(fits == [0, 100, 250, 500, 1000, 4000], "leave-one-out counterexample")
require(Q("2.416")**2 < Q("5.84") < Q("2.417")**2, "offset example")
ratio = Q(7200, 19)
require(2*ratio-1 == Q(14381, 19), "primary-source ratio")
require((4*ratio+1-Q("1438.93"))**2 < 16*ratio
        < (4*ratio+1-Q("1438.92"))**2, "doubled concentration bounds")

# K and Delta G columns of the same table agree, row by row, at 298.15 K (float check, 1e-9 margin)
import math
R = 8.314462618e-3
with Path(__file__).with_name("affinity.csv").open(newline="") as stream:
    rows = list(csv.DictReader(stream))
consistent = 0
for row in rows:
    k, dk = float(row["K_app_Minv"]), float(row["K_app_reported_plusminus_Minv"])
    g, dg = float(row["delta_G_kJ_per_mol"]), float(row["delta_G_plusminus"])
    lo, hi = -R*298.15*math.log(k+dk), -R*298.15*math.log(k-dk)
    if lo <= g+dg+1e-9 and hi >= g-dg-1e-9:
        consistent += 1
require(consistent == 7, "K versus Delta G consistency")
# SAMPL8 CB[8] ranked statistics — centered RMSE sqrt(RMSE^2 - ME^2) of every submission stays above 1 kcal/mol
with Path(__file__).with_name("CB8_ranked_statistics.csv").open(newline="") as stream:
    stats = list(csv.DictReader(stream))
centered = [math.sqrt(float(s["RMSE"])**2 - float(s["ME"])**2) for s in stats]
require(len(stats) == 10 and 1.81 < min(centered) < 1.83 and 4.34 < max(centered) < 4.36, "SAMPL8 centered RMSE")
# Section 2 witness: same data at 0 and c0, selectivity 4/5 versus 9/5 at 2c0 (exact)
qa = lambda u: 1 + Q(9, 10)*u + Q(1, 10)*u*u
qb = lambda u: 1 + Q(1, 10)*u + Q(9, 10)*u*u
require(qa(1) == qb(1) == 2 and Q(6, 5)*qa(2)/qb(2) == Q(4, 5) and Q(6, 5)*qb(2)/qa(2) == Q(9, 5), "selectivity witness")
# Section 4: linear model on the six retained intervals is feasible exactly for K1 in about [68.7, 89.6] per M; 720-820 is infeasible
six = [r for r in rows if int(r["added_NaCl_mM"]) != 10]
def feasible(k1):
    xs = [(Q(r["added_NaCl_mM"]) + Q("12.3"))/1000 for r in six]
    lo = max((Q(r["K_app_Minv"]) - Q(r["K_app_reported_plusminus_Minv"]))*(1 + k1*x) for r, x in zip(six, xs))
    hi = min((Q(r["K_app_Minv"]) + Q(r["K_app_reported_plusminus_Minv"]))*(1 + k1*x) for r, x in zip(six, xs))
    return lo <= hi
require(feasible(Q("68.7")) and feasible(Q("89.6")) and not feasible(Q("68.6")) and not feasible(Q("89.7")), "feasible cation constant")
require(not any(feasible(Q(k)) for k in range(720, 821, 5)), "direct 770+-50 constant excluded")
# Section 4: single-site reciprocal fit chi^2 over the six retained points (stated model Ka=19815/(1+76.46*cNa))
chi2 = sum(((19815.0/(1 + 76.46*(float(r["added_NaCl_mM"]) + 12.3)/1000) - float(r["K_app_Minv"]))/float(r["K_app_reported_plusminus_Minv"]))**2 for r in six)
require(1.5 < chi2 < 1.75, "chi2 fit (four df)")
# Section 4: Record-Lohman constant-Z power law K ~ [Na]^(-Z) also excluded; {0,250,500} is a minimal infeasible set
def box(a):
    y, e = float(rows_by[a]["K_app_Minv"]), float(rows_by[a]["K_app_reported_plusminus_Minv"])
    return math.log((a + 12.3)/1000.0), (math.log(y - e), math.log(y + e))
def line_feasible(S):
    pts = [box(a) for a in S]
    import itertools as _it
    cand = []
    for i, j in _it.combinations(range(len(pts)), 2):
        xi, (li, hi_) = pts[i]; xj, (lj, hj) = pts[j]
        if xi == xj:
            continue
        for vi in (li, hi_):
            for vj in (lj, hj):
                b = (vj - vi)/(xj - xi); A = vi - b*xi; cand.append((A, b))
    return any(all(lo - 1e-9 <= A + b*x <= hi + 1e-9 for x, (lo, hi) in pts) for A, b in cand)
rows_by = {int(r["added_NaCl_mM"]): r for r in rows}
require(not line_feasible([0, 250, 500]) and line_feasible([0, 250]) and line_feasible([250, 500]) and line_feasible([0, 500]), "Record-Lohman constant-Z excluded (IIS {0,250,500})")
print("PASS convex_bound=5311370/4787 held_out=10mM remaining_intervals=6/6 K_vs_dG=7/7 sampl8_centered_min=%.2f witness=4/5,9/5 K1_feasible=[68.7,89.6] chi2=%.2f record_lohman_IIS={0,250,500}" % (min(centered), chi2))
