# Changelog

## Version 1.0.3 — January 1, 2027

Post-release review revision over public version 1.0.2 (`doi:10.5281/zenodo.25849871`):

- **Finiteness and quantifier clarity (Section 1, Corollary 1):** Defined `c_frac^*(r)` and `c_block^*(r)` in `N ∪ {∞}` as infimum/supremum (noting Wood gives `c_frac^*(3) <= 6` and Theorem 1 proves finiteness of `c_block^*(r)`), and stated Corollary 1's quantifier explicitly over all nonempty finite simple graphs `G`.
- **Working baseline derivation (Section 1):** Added the one-line derivation `(r-1) + (3r-6) + (2r-3)(r-1) = 2r^2 - r - 4` for the un-cited naive baseline.
- **Theorem 1 proof details:** Inserted the two explicit consequences of the cut-vertex hypothesis (endpoint separation for bridge orientation and laminarity of `S_j` for parent-bridge uniqueness) and clarified the `t = 2` single-bridge bound.
- **Bibliography, witnesses, and scope:** Added Cames van Batenburg (2026) to the bibliography; added the sentinel-summation sentence in Theorem 2; added rows `r = 7` and `r = 9` to Table 2; added the one-line proof of `T_3(3) = S_3(3) = 3` and printed the `T_4(4)` witness omission list; recorded the T4 block statistics (72 blocks, `|Z| <= 4`, `t ∈ {0, 2}`) in Appendix A.
- **Metadata and status line:** Bumped version to 1.0.3 and aligned `RUN_RECORD.md` status cleanly with public version 1.0.2 (`10.5281/zenodo.25849871`).

## Version 1.0.2 — January 1, 2027

- Public release (`doi:10.5281/zenodo.25849871`): cut-vertex hypothesis and direct cut-edge proof of Theorem 1, `S_j` sum proof at `r = 3`, parity-split all-`r >= 4` column-sum proof for Theorem 3, definitions of `h(G), S_r(L), T_r(L), c_frac^*(r)`, and Appendix verifier scope notes.

## Version 1.0.1 — December 31, 2026

- Public release (`doi:10.5281/zenodo.25838962`): block-level definitions, conditional Corollary 1, bridge-sum derivation, normalized star lower bound, explicit Table 1 odd-case construction, and `S_4(4) = 5` witness.

## Version 1.0.0 — December 31, 2026

- Initial manuscript (`doi:10.5281/zenodo.25827980`).
