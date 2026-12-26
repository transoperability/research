# Changelog

## 1.0.0 — 2026-12-22
- Determined the third hentriacontic level ($m \le 31$, $0 \le k \le 119$) modulo $M_Y = 3^{96}$ ($M_D = 3^{93}$) under the locked $B_{20} = 3^{20}$ harmonic block engine.
- Certified full closure of $Q_{729}(\sigma)^{30} \bmod 729$ (`60/60` on `[60, 119]`, adding `k=118: 486 = 2*3^5`), establishing simultaneous triple closure of layers `m = 28, 29, 30` (`64/64`, `62/62`, `60/60`).
- Certified balanced advance of $Q_{27}(\sigma)^{31} \bmod 27$ from `40/58` to `51/58` on `[62, 119]` (`11` new entries at `v_3 = 2`, balanced split `(17, 17, 17)`, `7` gaps left).
- Bundled reproducible `pathlib.Path`-only figure script (`generate_fig.py`) and read-only pure-stdlib verifier (`64/64` checks, dual-mode SHA-256 matched, `3/3` mutations rejected).
