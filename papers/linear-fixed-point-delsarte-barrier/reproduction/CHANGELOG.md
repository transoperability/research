# Changelog

## Version 1.0.2 (December 2026)

Following post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25548693`):

- **Theorem 3.1 (Finite-order LP feasibility)**: Replaced the overclaimed "exact sharp boundary / last order at `n = 16`" phrasing with the exact proved statement that the multi-degree Delsarte–Farkas LP fails to eliminate `k = floor(n/2)` at `n = 17` and `n = 18` (making no unproved monotonicity claim for `n >= 19`), and added Open Question 6.3.
- **Theorem 3.3 (Actual-code 3/5 ceiling) & Lemma 3.2**: Separated the LP relaxation witnesses from the systematic-basis `3/5` ceiling (which applies to actual linear fixed-point codes `Fix(A)` via `w_max(C) >= k`), added Open Question 6.4 on the asymptotic ceiling of the LP relaxation itself, and added Lemma 3.2 closing the codimension-1 (`w_max(C) = n - 1`) boundary case directly (`d^+(v) = 0`, full-support exclusion, and `k <= floor((n - 1)/3) <= floor((3n - 3)/5)`).
- **Attribution, definitions, and proofs**: Cited the companion series works (`doi:10.5281/zenodo.25301409`, `doi:10.5281/zenodo.25313004`, `doi:10.5281/zenodo.25314022`, `doi:10.5281/zenodo.25314046`) for Eq. (1) and finite-order exclusions; replaced the Aracena/Gadouleau attribution for `d_min(C) >= 3` and `1 notin C` with a self-contained proof; defined `F_7 = Simplex(7)`; added the one-line justification of `d^+(v) = 2` under full support in Theorem 4.1; and clarified digon-free pivot covering in Open Question 6.1.
- **Verifier (`verification/verify_delsarte_barrier.py`)**: Strengthened `verify_family_Ca` to check exact divisibility `(n1 * (n1 - 7)) % 12 == 0` and exact equality `A3_total == n_a`, added verification of the `c = 1` inequality across `4 <= n <= 500`, removed the contradictory `argument-free` wording, and stated `1 <= k < n` explicitly in Section 5.
- **Packaging & metadata**: Unified the manifest filename to `SHA256SUMS` across all documentation, added both `www.transoperability.com` and `www.transoperability.org` on page 1, and aligned house Acknowledgments and Use of AI tools statements.

## Version 1.0.1 (December 2026)

Following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25314322`):

- Corrected the parenthetical `n >= 12` simplification in Theorem 3.2 (now Theorem 3.3) to record the unique exception `n = 14`, added the elementary branch-comparison proof, and extended `verification/verify_delsarte_barrier.py` with an exact `12 <= n <= 500` scan and `--negative` control mode.

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25314322`).
