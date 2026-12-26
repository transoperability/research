# Changelog

## Version 1.0.2 (2026-12-26)
- Section 4: Spelled out the four-block unit-prefix pivot orbit-matrix construction (`build_cut_variance_orbit_matrix`) as explicit formulas, added the single-outlier positive parameter column `(p_bg, k, E_1, u_{E,1})` to Table 2, and narrowed the Abstract, Introduction item (c), Section 4 title, and Theorem 4.1 from "Cut-Cone Realizability" to "Orbit-Matrix Full Rank" with an explicit scope disclaimer.
- Section 1: Added Proposition 1.1 giving a self-contained proof of generator minimality and the non-complete-intersection property via Delorme's gluing characterization.
- Sections 2, 3, 5: Wrote out the greedy witness algorithm and iteration bound in Theorem 2.1, defined `W_tot` in Lemma 3.1, aligned `V_last_bound` with Eq. (10), elevated the `V_perm(a) = V_AP(m,d,s) - 1` conjecture to Open Question (1), noted `L = 46 = g_+(a) + 1` in Figure 1 caption, and cleaned PDF metadata keywords.
- Verifier & Packaging: Added strict CLI flag rejection (exit code `2`) and hardcoded Table 1 and Table 2 assertions plus the singular pivot counterexample check in `verify_apbox_frob.py`; synchronized exact PDF byte size and SHA-256 across `README.md`, `RUN_RECORD.txt`, `manifest.json`, and `SHA256SUMS.txt`, and updated Concept/Previous-version DOI metadata.

## Version 1.0.1 (2026-12-22)
- Previous Zenodo release (`10.5281/zenodo.25510572`).
