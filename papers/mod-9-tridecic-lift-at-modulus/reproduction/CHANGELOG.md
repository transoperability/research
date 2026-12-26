# Changelog

## 1.0.0 (2026-12-20)
- Initial release advancing the pure-tridecic 3-adic window ($3^{40}$--$3^{42}$) to modulus $3^{41} = 36,472,996,377,170,786,403$.
- Certified $c_{13} = 600,378,541,187,996,484$ ($v_3 = 36$, $u_9 = 4$); `0/120` tridecic mismatches; `66/120` dodecic-only mismatches split `31/14/21` (`22+9`, `0+14`, `13+8`).
- Certified 28-term contiguous $Q_9(\sigma)^{13} \bmod 9$ ($\max\mathrm{shift} = 53$, unique multiple of 3 at $6\sigma^{53}$).
- Verified $B = 3^{10}$ Wolstenholme shift mod $3^{41}$ (cross-checked mod $3^{43}$), base block $m = 122$ (`d_40 = 2, 2, 2`), and twin repunit re-convergence at $m = 28$ ($2 \cdot 3^{40}$, eleven consecutive levels $h = 31$--$41$).
- Pure stdlib read-only verifier: `passed=66 failed=0`, `diff_bytes=0`, 3/3 mutation tests caught (`rc=1`).
- Included corrected Rosen (2013) citation (`IJNT 9(8), 2033-2052`) and Open Question 3 computational observation verified for $n = 2, 3, 4$.
