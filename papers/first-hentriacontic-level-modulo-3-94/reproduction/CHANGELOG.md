# Changelog

## 1.0.0 (pre-flight refresh) — 2026-12-22
- Replaced `import os` in `paper/generate_fig.py` with `pathlib.Path` (zero `os` imports).
- Tightened wording in the Abstract to scope `c_31` activation and `B_19` congruence explicitly to the tested range `0 <= k <= 119` and stated moduli.
- Refreshed `SHA256SUMS` and recompiled `paper/main.pdf` cleanly.

## 1.0.0 — 2026-12-22
- Initial release establishing the first hentriacontic level modulo `3^94` (`M_D = 3^91`).
- Activates `Q_3(sigma)^31 mod 3` (22/58 on `[62, 119]`, three period-27 clusters).
- Computes 21 new `v_3 = 3` entries in `Q_81(sigma)^30 mod 81` (54/60 on `[60, 119]`, 6 gaps left).
- Confirms frozen closures of `Q_2187(sigma)^29 mod 2187` (62/62 on `[58, 119]`) and `Q_59049(sigma)^28 mod 59049` (63/63 on `[56, 118]`).
- Certifies locked `B_19` harmonic engine at its final defect-free modulus `3^94` (`defect mod 3^95 = 2*3^94`).
- Bundles read-only pure-stdlib verifier (`90/90 PASS`, dual-mode deterministic, 3/3 mutations rejected).
