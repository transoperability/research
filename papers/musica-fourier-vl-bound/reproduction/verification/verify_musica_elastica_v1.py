#!/usr/bin/env python3
"""Independent verifier for FOURIER_VL_BOUND C4 (path) and C5 (98ec elastica witnesses & C4 comparison)."""
import json
import pathlib
import sys
import numpy as np
from scipy.optimize import brentq
from scipy.special import ellipe, ellipj, ellipk, jn_zeros

ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(pathlib.Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import verify_c4_timebounds as c4


def run_checks():
    # 1. Cross-check 2x2 linear-solve C4 minimum across 11 t points (including t=1/3, 2/3 boundary)
    c4_records = []
    worst_c4 = 0.0
    for t in (0.0, 0.1, 0.2, 0.25, 1 / 3, 0.4, 0.5, 2 / 3, 0.8, 0.9, 1.0):
        l2, d = c4.nodal_min(t)
        if abs(d[0] + d[1] + d[2] - 3.0) >= 1e-9 or min(d) < -1e-9:
            raise ValueError(f"Invalid C4 point at t={t}: {d}")
        pred = 2.0 / (3.0 * (1.0 - 3.0 * t * (1.0 - t)))
        diff = abs(l2 - pred)
        worst_c4 = max(worst_c4, diff)
        c4_records.append({"t": round(t, 6), "d": [round(x, 6) for x in d], "L2_sq": round(l2, 10)})
    if worst_c4 >= 1e-12:
        raise ValueError(f"C4 mismatch: {worst_c4}")

    # 2. Compute continuum figure-eight elastica constant C = varpi*/pi^2 and compare vs first-sine j_{0,1}^2/2
    m_star = float(brentq(lambda m: ellipk(m) - 2.0 * ellipe(m), 0.5, 0.99))
    K_star = float(ellipk(m_star))
    C_elastica = 16.0 * K_star * K_star * (m_star - 0.5) / (np.pi ** 2)
    j01 = float(jn_zeros(0, 1)[0])
    C_sine = (j01 ** 2) / 2.0
    if not (C_elastica < C_sine):
        raise ValueError("Expected elastica constant < first-sine constant")

    # 3. Finite-n upper witnesses for microscopic shift s=1 (n in {16,32,64,128,256,512} x 5 t values = 30 checks)
    micro = []
    for n in (16, 32, 64, 128, 256, 512):
        a = 2.0 * np.arcsin(np.sqrt(m_star) * ellipj(4.0 * K_star * np.arange(n) / n, m_star)[0])
        r = float(brentq(lambda rr: float(np.cos(rr * a).mean()), 0.9, 1.1))
        y = r * a / (2.0 * np.pi)
        Y = np.fft.fft(y)
        j = np.fft.fftfreq(n) * n
        Y[n // 2] = 0.0
        for t in (0.0, 0.25, 0.5, 0.75, 1.0):
            M = 1.0 - t + t * np.exp(2j * np.pi * j / n)
            X = np.divide(Y, M, out=np.zeros_like(Y), where=np.abs(M) > 1e-12)
            x = np.fft.ifft(X).real
            d = np.roll(x, -1) - x
            yy = (1.0 - t) * x + t * np.roll(x, -1)
            res = float(abs(np.exp(2j * np.pi * yy).mean()))
            min_gap = float(min(1.0 + d))
            nE = float(n * (d @ d))
            if min_gap <= 0.0 or res >= 1e-10:
                raise ValueError(f"Micro witness failed at n={n}, t={t}: gap={min_gap}, res={res}")
            micro.append({"n": n, "t": t, "nE": round(nE, 9), "min_gap": round(min_gap, 9), "residual": res})

    # 4. Finite-n macroscopic resonance witnesses (s=floor(n/2), t=0.5, n in {63,64,127,128,255,256,511,512} -> 4C)
    Mgrid = 4096
    rgrid = np.arange(Mgrid) / Mgrid
    theta = 2.0 * np.arcsin(np.sqrt(m_star) * ellipj(4.0 * K_star * rgrid, m_star)[0])
    coeff = np.fft.fft(theta) / Mgrid
    macro_q2 = []
    for n in (63, 64, 127, 128, 255, 256, 511, 512):
        jh = np.arange(1, 16, 2)
        k = 2 * jh
        s = n // 2
        t = 0.5
        u = np.arange(n) / n
        a = 2.0 * np.real(np.exp(2j * np.pi * np.outer(u, k)) @ coeff[jh])
        b = float(brentq(lambda bb: float(np.cos(bb * a).mean()), 0.9, 1.1))
        X = b * coeff[jh] / (2.0 * np.pi) / ((1.0 - t) + t * np.exp(2j * np.pi * k * s / n))
        x = 2.0 * np.real(np.exp(2j * np.pi * np.outer(u, k)) @ X)
        y = (1.0 - t) * x + t * np.roll(x, -s)
        d = np.roll(x, -1) - x
        res = float(abs(np.exp(2j * np.pi * y).mean()))
        min_gap = float(min(1.0 + d))
        nE = float(n * (d @ d))
        if min_gap <= 0.0 or res >= 1e-10:
            raise ValueError(f"Macro witness failed at n={n}: gap={min_gap}, res={res}")
        macro_q2.append({"n": n, "s": s, "nE": round(nE, 9), "target_4C": round(4.0 * C_elastica, 9), "min_gap": round(min_gap, 9)})

    return {
        "c4_max_abs_diff": worst_c4,
        "c4_samples": c4_records,
        "m_star": m_star,
        "K_star": K_star,
        "C_elastica": C_elastica,
        "C_sine": C_sine,
        "C_4": 4.0 * C_elastica,
        "C_9": 9.0 * C_elastica,
        "micro_count": len(micro),
        "micro_n512_t05": next(r for r in micro if r["n"] == 512 and r["t"] == 0.5),
        "macro_q2_count": len(macro_q2),
        "macro_n511_n512": [r for r in macro_q2 if r["n"] in (511, 512)],
    }


def main():
    res = run_checks()
    wpath = ROOT / "witnesses" / "musica_elastica_witnesses.json"
    if wpath.exists():
        stored = json.loads(wpath.read_text(encoding="utf-8"))
        if abs(stored["C_elastica"] - res["C_elastica"]) > 1e-12 or stored["micro_count"] != res["micro_count"]:
            raise ValueError("Stored witness mismatch")
    else:
        wpath.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(
        f"ALL_VERIFIED c4_diff={res['c4_max_abs_diff']:.2e} "
        f"C_elastica={res['C_elastica']:.6f} C_sine={res['C_sine']:.6f} "
        f"4C={res['C_4']:.6f} micro={res['micro_count']} macro_q2={res['macro_q2_count']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
