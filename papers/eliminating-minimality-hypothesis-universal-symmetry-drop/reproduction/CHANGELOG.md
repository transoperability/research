# Changelog

## Version 1.0.4 (December 2026)

Following post-release review of Version 1.0.3 (`doi:10.5281/zenodo.25554357`), this maintenance release completes the Branch 3 optimization proof in Theorem 4.1, strengthens `verify_nonmingen.py`, and synchronizes bibliography DOIs and archive metadata without altering any theorem statement, Table 1, or Figure 1:

1. **Theorem 4.1, Branch 3 Optimization (Section 4):** Added the complete elementary derivation over all integers `r >= 1`, `s_1 >= 0`, `rest = d - 1 - r - s_1 >= 0` (for all `d >= 2`), proving `B_{alpha,iota}(r, s_1, rest) <= T*(d) + 1` everywhere and characterizing the exact three attaining boundary regimes (all with `d >= 5` and `rest = 0`).
2. **Verifier Strengthening & Section 7 Scoping (`verify_nonmingen.py`, Section 7):** Replaced the tautological low-drop Case B check (`d in {2, 3, 4}`) with exhaustive exact enumeration of all 60 admissible `(r, s_1, rest, c, w_c, placement)` subcases; added an explicit verification gate for the `d = 5` non-minimal witness `<14, 25, 29, 36, 38>`, `m = 28` (`t = 7, e = 5, t - e = 2`); and scoped Section 7 precisely to what the script certifies.
3. **Expository Clarifications:** Added `"for all even d >= 10"` to the Abstract; added the `phi` fixed-point parity argument in Regime 1 of Theorem 4.1; clarified the cancellation `-ceil((r - f)/2) + 1_{c != 0, w_c in R_0^+} <= 0` at `(1, 1, 0)` and `(2, 1, 0)` in Theorem 5.1; and spelled out `L_extra` as `"extra lost pairs"` on first use.
4. **Bibliography & Archive Metadata:** Updated all five companion Jung self-citations with their exact titles and Zenodo concept DOIs (`25470019`, `25472285`, `25472888`, `25473470`, `25474108`), added Apéry (1946), standardized the integrity manifest to `SHA256SUMS.txt`, and synchronized all byte sizes and SHA-256 hashes in `README.md`, `RUN_RECORD.txt`, and `CITATION.cff`.

## Version 1.0.3 (December 2026)

- Repaired two localized proof steps in Branch 3 of Theorem 5.1 (`d = 4`), polished four minor expository points, and marked the module docstring in `verify_nonmingen.py` as raw (`doi:10.5281/zenodo.25554357`).

## Version 1.0.2 (December 2026)

- Completed the `r >= 1` optimization in Branch 2 of Theorem 4.1 and the residue-fiber uniqueness proof in Theorem 6.1(3) (`doi:10.5281/zenodo.25516977`).

## Version 1.0.1 (December 2026)

- Repaired three proof steps (`U`-hereditary subset `M'`, closed form `floor((d^2 - 6d + 8)/2)`, and Branch 2 of Theorem 5.1), sharpened the `d = 2` witness in Table 1 to `<3, 7, 8>`, and scoped Open Question 1 (`doi:10.5281/zenodo.25487659`).

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25474180`).
