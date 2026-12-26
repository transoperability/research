# Changelog

## 1.0.1 — 2026-12-22

- Post-release review fix: corrected the unit residue statement for `c_11 = 3^30 * C_10 / 2^10` (`C_10 = 16,796`). The residue `8` holds modulo `9` (`u_9 = 8`), whereas the exact unit is `26 = -1 mod 27` (and `80 mod 81`), and it enters the computation only through `c_11 mod 3^32`.
- Replaced the vacuous verifier check `c_11_unit_mod_27_eq_8` (which read `(c_11 mod 3^32) // 3^30`) with `c_11_unit_mod_27_eq_26` computed from the exact rational `c_11`.
- Clarified in Section 2 that the coefficients of `sigma^27` and `sigma^30` in `Q_9^11` vanish modulo `9`.
- Clarified in the Abstract and Table 2 discussion that this verifier certifies `h = 35` (`m = 22`), while `h = 31`--`34` come from earlier modulus levels.
- Corrected the title, issue, and page range of Rosen (2013) (`Multiple harmonic sums and Wolstenholme's theorem`, IJNT 9(8), 2033--2052).

## 1.0.0 — 2026-12-20

- Lifted exact certification of the pure-undecic window `3^34`–`3^36` from modulus `3^34` to `3^35 = 50,031,545,098,999,707` (delta `3^32 = 1,853,020,188,851,841`).
- Certified `c_11 = 1,647,129,056,757,192` (`v_3 = 30`, unit residue `8 mod 9` and `8 mod 27`) via the exact Catalan valuation identity `v_3(c_m) = 3m - 3 + v_3(C_{m-1}) >= 3m - 3`.
- Confirmed `0/120` undecic mismatches and `87/120` decic-only mismatches (`56` mod-3 layer + `31` new mod-9 layer; class totals `24/33/30`).
- Certified the `22`-term sparse expansion of `Q_9^11 mod 9` (`max_shift = 45`, vanishing at `27` and `30`).
- Confirmed Wolstenholme `B = 3^10` quadratic shift balance `BS_1 = B^2 e_2 = 17,020,333,586,490,984 (mod 3^35)` and direct agreement modulo `3^37`.
- Extended the alternating twin repunit re-convergence pattern to `(2, 1, 2, 1, 2) * 3^(h-1)` at `m = 22` (`y_1 = y_2 = 2 * 3^34 = 33,354,363,399,333,138`).
