# Changelog

## 1.0.0 (2026-12-20)
- Initial release opening the pure-tridecic 3-adic window ($3^{40}$--$3^{42}$) at modulus $3^{40} = 12,157,665,459,056,928,801$.
- Certified $c_{13} = 1 \cdot 3^{36}$ ($0/120$ tridecic mismatches; $35/120$ dodecic-only mismatches split $22/0/13$).
- Certified full-density 27-term $Q_3(\sigma)^{13} \bmod 3$ ($\max\mathrm{shift} = 52$, $9/9/9$ mod 3).
- Verified $B = 3^{10}$ Wolstenholme shift mod $3^{40}$ (cross-checked mod $3^{42}$), base block $m = 122$, and twin repunit re-convergence at $m = 27$ ($1 \cdot 3^{39}$, ten consecutive levels $h = 31$--$40$).
- Pure stdlib read-only verifier: `passed=65 failed=0`, `diff_bytes=0` between normal and `-O` modes, 3/3 mutation tests caught (`rc=1`).
- Included corrected Rosen (2013) citation (`IJNT 9(8), 2033-2052`) and reframed Open Question 3 as a computational observation verified directly for $n = 2, 3, 4$.
