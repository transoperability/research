# Changelog

## Version 1.0.1 (2027-01-01)

- Added a self-contained Definitions box in Section 1 covering the formal variable, Hensel branch recursion, normalized series, binomial expansion terms, Gauss-factorial block and symmetric sums, base block index (`b_base = 122`), and inherited tower indices.
- Corrected the definition of `q_k` from modulo `3^(k-3)` to `T_k / 54 mod 3^24` (matching Table 1 and the verifier), and added explicit divisibility guards for `27 | T_k` and `27 | (y_k - gamma_k)` up to `k = 120`.
- Corrected Theorem 1 to state agreement for `Delta_k` modulo `3^24` (with truncation justification `v_3(c_m) >= 24` for `m >= 9`), and added the four-term reduction `Q(sigma) = sigma^2 + 2*sigma^3 + 2*sigma^4 + 6*sigma^5 (mod 9)`.
- Added the closed form for `c_m` via Catalan numbers and the general ceiling rule `m < N/3`, plus a Table 1 footnote clarifying that `T_28..T_30` vanish trivially from `3^(k-1)`.
- Strengthened Section 4 with the explicit expansion `P_B(rB) = P_B(0)(1 + 5*3^29*(r + r^2) + O(3^49))` (implying constancy modulo `3^29` for every integer `r`), verified directly modulo `3^34` for `r = 1, 2`.
- Verified base block `k = 366, 367, 368` directly by Hensel inversion without `eval_yk_fast`, scoped twin-tower entries (`m = 4..15`) as conditional fast-evaluator outputs, marked `m = 15` vanishing as trivial modulo `3^27`, and noted in Figure 1 caption that `m = 15` lies outside panel (b).
- Replaced an unrelated economics reference and its opening sentence with Granville (1997), Cosgrave and Dilcher (2011), Wolstenholme (1862), and the companion `3^26` record (`doi:10.5281/zenodo.25424870`).
- Shortened the title to plain field language preserving `3^(27)` in PDF metadata, added the Keywords line and Key idea box, updated the author signature, and answered Open Question 1 for modulo `3^28` (`T_27 = 8*3^26`, `T_28 = 2*3^27`, 51 mismatches, earliest `k = 18`, split `17/17/17`).
- Upgraded the verifier with `v3_frac`, CLI parsing (`--negative 1|2|3` exiting 1; unknown flags exiting 2), direct block-constancy checks, direct base-block Hensel inversion, and `mod 3^28` checks (`61/61 PASS` in both standard and `-O` modes).
- Post-release review update: corrected remainder term in Key idea box and Section 4 from O(3^49) to O(3^34) with the j <-> B-j pairing explanation; settled the 17/17/17 symmetry of t_9 mod 3 in Section 5 via Q^9 and Lucas' theorem, keeping the 29/31/30 occupancy of t_8 mod 9 open.
