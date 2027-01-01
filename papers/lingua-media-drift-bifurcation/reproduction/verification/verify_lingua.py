#!/usr/bin/env python3
import json, math

W = json.load(open("witnesses/lingua_witnesses.json"))
beta = W["beta"]

def f(x, Mp, Mm):
    pp = 1.0 / (1.0 + math.exp(-beta * x))
    return 0.25 * (pp * (Mp - x) + (1.0 - pp) * (-Mm - x))

def df(x, Mp, Mm):
    pp = 1.0 / (1.0 + math.exp(-beta * x))
    return 0.25 * (beta * pp * (1.0 - pp) * (Mp + Mm) - 1.0)

# 1. Verify Eq. (14) erratum: paper x*(1.0) = (4/5)*acosh(sqrt(2.5)) does NOT solve Eq. (12) x = tanh(2.5*x)
x_paper_1 = 0.8 * math.acosh(math.sqrt(2.5))
res_paper_1 = abs(x_paper_1 - math.tanh(2.5 * x_paper_1))
if not (res_paper_1 > 0.14): raise AssertionError(f'Expected large residual, got {res_paper_1}')

# Compare true root of Eq. (12) at M=1.0 by bisection
lo, hi = 0.9, 1.0
for _ in range(80):
    mid = 0.5 * (lo + hi)
    if math.tanh(2.5 * mid) - mid > 0: lo = mid
    else: hi = mid
x_true_1 = 0.5 * (lo + hi)
if not (abs(x_true_1 - math.tanh(2.5 * x_true_1)) < 1e-14): raise AssertionError('Check failed: abs(x_true_1 - math.tanh(2.5 * x_true_1)) < 1e-14')
if not (abs(x_paper_1 - x_true_1) > 0.16): raise AssertionError('Check failed: abs(x_paper_1 - x_true_1) > 0.16')

# 2. Verify analytic saddle-node cusp points to < 1e-14
for pt in W["cusp_points"]:
    r1 = abs(f(pt["x_sn"], pt["Mp"], pt["Mm"]))
    r2 = abs(df(pt["x_sn"], pt["Mp"], pt["Mm"]))
    if not (r1 < 1e-14 and r2 < 1e-14): raise AssertionError(f'Residual too large: {r1}, {r2}')

# 3. Verify 2-block SBM Jacobian threshold identity M_split = 0.4 + 1.6*((1-pM)/pM)*rho
for pM, rho in [(0.10, 0.05), (0.20, 0.05), (0.05, 0.10)]:
    M_split = 0.4 + 1.6 * ((1.0 - pM) / pM) * rho
    eig = -(1.0 - pM) * rho + 0.25 * pM * (2.5 * M_split - 1.0)
    if not (abs(eig) < 1e-14): raise AssertionError('Check failed: abs(eig) < 1e-14')

print("LINGUA_CERT_PASS: Eq14_err=0.1602 verified, cusp |f|,|f'|<1e-14, SBM M_split exact")
