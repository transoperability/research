# Changelog

## 1.0.3 (2026-12-23)
- Following post-release review, inserted the explicit Catalan-number proof of $v_3(\binom{1/2}{m}54^m) = 3m + v_3(C_{m-1}) \ge 3m$ (giving $22$ at $m=7$ since $v_3(C_6)=v_3(132)=1$ and $\ge 24$ for $m\ge 8$) into Theorem 1 proof.
- Added classical citations and bibliography entries for Granville (1997), Hensel (1908), Lucas (1878), and Wolstenholme (1862).
- Explicitly displayed `+ 0\sigma^{22}` in the expansion of $Q_{27}(\sigma)^6 \pmod{27}$ in Theorem 1 (independently confirmed zero).
- Qualified Theorem 2 title as `Observed Sharp Modulo-27 Sextic Cancellation Split (1 <= r <= 100)`.
- Renamed manuscript source to `paper/main.tex` (and output to `paper/main.pdf`), wrapped archive in versioned top-level directory `true-final-pure-sextic-ceiling-1.0.3/`, removed non-domain keywords from PDF metadata and `CITATION.cff`, and aligned page-1 dual URLs, Concept DOI `10.5281/zenodo.25421142`, and previous version v1.0.2 (`10.5281/zenodo.25553167`).

## 1.0.2 (2026-12-22)
- Post-release review fix: corrected Section 3 (after Table 2) to note that evaluating `y_k` modulo `3^22` fixes the leading unit modulo `27` only for `m <= 7` (the Table 2 entries `u` at `m = 8, 9` are residues modulo `9` and `3`). Added exact modulo-`3^25` evaluation (at `B = 3^11`, including the `m = 7` septic term), proving that mod-`27` period-`2` self-similarity continues through `m = 10` on both branches (`d_3 = 1`: `2, 25, 2, 25, 2, 25, 2`; `d_3 = 2`: `14, 13, 14, 13, 14, 13, 14`; `v_3(y_k) = m + 12`).
- Post-release review fix: updated Theorem 1 proof (Verification summary) to give the all-`k` truncation proof (`S_k in Z[1/2]` implies `v_3(T_k) >= k - 1 >= 22` for all `k >= 23`, together with `v_3(T_22) = 22` and `v_3(binom(1/2, m) * 54^m) >= 22` for all `m >= 7`), treating `0 <= k < 120` as an independent numerical check.
- Updated Abstract, Figure 1 caption, and Open Question 3 to reflect the modulo-`3^25` `m = 4..10` range.
- Regenerated Figure 1(b) with the explicit y-axis label `v_3(y_k) at twin witnesses`.
- Extended `verification/verify_mod31381059609_sextic.py` with Section 6 (`mod 3^25`, 15 new checks; grand total `73/73 PASS`, dual-mode stdout SHA-256 `d435e1fc26e5403c610345e8f01502f8aa12dab564b06dfc885f85d2a424c7e6`).

## 1.0.1 (2026-12-22)
- Post-release review fix: corrected Section 3 wording to mod-27 scope, clarified Open Questions 1–3 and Theorem 1 summary.
- Unchanged verifier (`58/58 PASS`, dual-mode stdout SHA-256 `1b1d07766856acf480717676e124caac98c2959090170fbffd47b83b5d32240e`).

## 1.0.0 (2026-12-19)
- Initial archived release establishing the exact modulo-3^22 (31,381,059,609) pure-sextic perturbation law.
- Proved 3^22 is the true final pure-sextic ceiling (v_3(binom(1/2, 7) * 54^7) = 22, so septic activates at 3^23).
- Verified sharp mod-27 sextic cancellation split (t_6(27r+7) breaks at 12 values; t_6(81r+7) vanishes for all 1 <= r <= 100).
- Extended the twin repunit escalation tower through m = 10 (k = 15,690,601,249), documenting period-2 self-similarity and m = 9 re-convergence at 1 * 3^21.
- Added read-only pure-stdlib Python verifier (58/58 PASS, 3/3 adversarial mutations detected with rc=1).
