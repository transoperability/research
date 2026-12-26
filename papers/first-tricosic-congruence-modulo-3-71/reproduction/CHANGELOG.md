# Changelog

## 1.0.1 (2026-12-24)

- Manuscript delta (`paper/main.tex`): added the explicit quartic $F(x)$, Hensel factorization, definitions of $S(\sigma)$ and $Q(\sigma)$, binomial derivation $\binom{1/2}{m} 54^m$, scoped four-level window and "First" phrasing, full proof of Theorem 1 for all $k \ge 0$, definitions of $B_r, F_r, P_0, S_1, e_2, d = 12$, honest fast-evaluator description for Table 2, `(\ge 71, -)` entry for $m = 59$, $T_{72} = T_{73} = 0$ note, hardcoded figure-caption note, dual house URLs (`transoperability.com` and `transoperability.org`), Concept DOI `10.5281/zenodo.25542866` (previous v1.0.0: `10.5281/zenodo.25542867`), and cleaned `pdfkeywords`.
- Verifier delta (`verification/verify_mod7509466514979724803946715958257547_tricosic.py`): added strict CLI parsing (`--mutate {1|2|3}` supported; unknown arguments exit `2`), added `T_div27_all_k` and `y_minus_gamma_div27_all_k` divisibility-by-27 checks across all `0 <= k < 120`, and wired `--mutate 1`, `--mutate 2`, `--mutate 3` negative-control paths (`65/65` checks in dual-mode; each mutant fails `64/65` with exit `1`).
- Metadata delta: updated `CITATION.cff`, `README.md`, `RUN_RECORD.md`, and `SHA256SUMS` to v1.0.1.

## 1.0.0 (2026-12-21)

- Opened the four-level tricosic window ($m = 23$, $v_3(C_{23}) = 2$, $v_3(c_{24}) = 71$) at precision $3^{71} = 7509466514979724803946715958257547$ ($M_D = 3^{68}$, active modulo $3$).
- Verified $63/63$ exact checks across standard and `-O` Python modes using $B = 3^{15} = 14348907$.
