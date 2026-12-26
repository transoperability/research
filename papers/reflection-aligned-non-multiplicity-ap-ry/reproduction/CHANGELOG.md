# Changelog

## Version 1.0.4 (2026-12-24) — Post-release review revision of v1.0.3 (`doi:10.5281/zenodo.25554311`)
- Aligned the definition of $T_{\max}^{\mathrm{non\text{-}mult}}(d)$ in the Abstract and Section 1 to non-multiplicity minimal generators $m \in \mathrm{msg}(S)$ with $\mu(S) < m$, matching the drop-1/drop-2 rigidity citations so Corollary 3.1 ($T_{\max}^{\mathrm{non\text{-}mult}}(d) > 0 \iff d \ge 3$) holds with zero scope gap.
- Replaced "breaking barriers" and unqualified "sharpness" framing in the title, abstract, Section 1, Theorem 2.2, Section 3, and Figure 1 with precise threshold-improvement and Proposition 2.3 attainment wording.
- Tightened two numerical inequalities in the proof of Theorem 2.2 ($\min(X) \ge (h+1)(4q+7) \ge h + 2k + 3$ and $N(c) \le \max(X) - 2h + 2k - 1$ using $m - \max(X) \ge 4k - h + 3$).
- Added Fröberg–Gottlieb–Häggkvist (1987) (`[FGH]`) for $t(S) = |\mathrm{PF}(S)|$, updated verified Zenodo DOIs for seven cited companion preprints, standardized the archive checksum manifest to `SHA256SUMS.txt`, and refreshed all byte sizes and SHA-256 hashes in `README.md` and `RUN_RECORD.md`.

## Version 1.0.3 (December 2026)

Following post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25513446`), this revision corrects Figure 1 and applies three targeted editorial clarifications:

1. **Figure 1 (`make_fig.py` and `fig_refalignnm.pdf`):** Corrected the "Prior best non-mult." curve across `6 <= d <= 18` to the exact prior maximum of [10] (`floor((d^2 - 6d + 5)/4)` for `d >= 7`) and [11] (`2hs + s^2 - 1` at `d = 5 + h + 2s`), giving `[0, 3, 5, 8, 11, 15, 19, 24, 29, 35, 41, 48, 55]` in panel (a) and `[0, 3, 5, 8, 11, 15]` in panel (b), and regenerated `fig_refalignnm.pdf`.
2. **Prior progression (Abstract and Section 1):** Noted that [10] (Theorem 2.2) already achieved positive non-multiplicity excess at `d = 7` (`t - e = 3`) and `d = 8` (`t - e = 5`).
3. **Verification scope (Abstract and Section 4):** Clarified that `verify_refalignnm.py` checks finite witnesses and finite parameter ranges (with Table 1 rows `d = 12..14` verified under `--full`), while the all-parameter results rest on the written proofs.
4. **Notation (Proposition 2.3):** Explicitly defined `R_2 = H^{-1}(2)` and `sigma_nm = m + h - 2` before use.

All theorems, numerical tables, and `verify_refalignnm.py` are unchanged from Version 1.0.2.

## Version 1.0.2 (December 2026)

- Targeted clarifications (`doi:10.5281/zenodo.25513446`) over Version 1.0.1 (`doi:10.5281/zenodo.25479970`).

## Version 1.0.1 (December 2026)

- Consolidated revision (`doi:10.5281/zenodo.25479970`) over Version 1.0.0 (`doi:10.5281/zenodo.25472738`).

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25472738`).
