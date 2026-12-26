## 1.0.2 — 2026-12-25 (Pre-flight Delta)

- Removed `out_pdf.parent.mkdir(parents=True, exist_ok=True)` from `generate_fig.py` (line 63); `paper/` already exists in the archive, so no directory creation call is needed.
- Manuscript PDF (`paper/main.pdf`) and verification script (`verification/`) are unchanged byte-for-byte from `1.0.2`.

# Changelog

## 1.0.2 (2026-12-25)
- Added complete self-contained Section 1 defining `c_3, c_2, c_1, c_0`, exact quartic factorization `(u^2 + p_0 u + r_0)(u^2 - P u + R)`, initial values, Hensel recurrence, `rho`, `S = (P + 2 rho)/4`, `T_k`, divisibility `27 | T_k` (`2 <= k <= 120`), and `q_k`.
- Removed the unrelated econometrics citation from Section 1 and the bibliography.
- Added a formal Proof of Theorem 1 and upgraded item 1 to a formal-power-series identity for all `k >= 0` (`v_3(c_m) >= 39` for `m >= 14`), scoping `0 <= k < 120` solely to the omission count of item 2.
- Added the shifted-factorial block evaluator formula (`n = q_b B + rem`) and qualified the external prior-record origin of `m = 122`, offsets `12395, 71444`, refill counts `0 -> 14`, and earlier streak heights `h = 31..41`.
- Upgraded Open Question 3 with the stronger congruence `B S_1 - B^2 e_2 == 11 * 3^(5n-1) (mod 3^(5n+2))` and `P_B^direct - P_B^quad == 11 * 3^(5n) (mod 3^(5n+3))` verified for `n in {4, 5, 6}` (with `n = 2, 3` units `(14, 5)` and `(20, 20) mod 27`).
- Unified notation (`P_B^direct - P_B^quad`), refined keyword (`Wolstenholme-type harmonic sums`), normalized `Acknowledgments.` and `Use of AI tools.`, and synced title/version metadata across `CITATION.cff`, `README.md`, and `RUN_RECORD.md`.
- Updated `generate_fig.py` to use `pathlib.Path(__file__).resolve().parent` (removing the hardcoded output path).
- Added 6 machine checks (4 quartic factorization residuals, `rho^2 == R`, `(4S - P)^2 == 4R`) and strict CLI controls (`--mutate`/`--negative` `{1,2,3}` exiting `1`; invalid arguments printing usage to `stderr` and exiting `2`) to the verifier (`80/80` checks passing, dual-mode deterministic).

## 1.0.1 (2026-12-20)
- Clarified normalization of `q_k` and distinguished harmonic balance from full shifted-product remainder; added Open Question 3 note.
