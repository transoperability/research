# Changelog

## 1.0.1
- Scoped Theorem 1, Abstract, Table 1, Table 2, and Closing Remarks to certified lower bounds (`>= 12`, `>= 8`, `>= 7`, at least 27 witnesses) at `wz_base = 10^8`; removed unqualified asymptotic survival claim.
- Corrected `point_inv` topology description: the mapping torus is orientable (monodromy `-I` on `H_1(T^2)`), with rational Betti numbers `(1,1,1,1)` and `F_2` Betti numbers `(1,3,3,1)` via the Wang sequence.
- Corrected denominator arithmetic (`287 + 251 + 335 = 873`) and updated per-grid Share percentages in Table 1 (`1.39%/0.70%`, `1.59%/0.80%`, `1.19%/0.60%/0.90%`).
- Corrected Lemma 1 proof coefficient (equivalent condition `4` vs. stronger verifier gate `8`), explicit eigenvalue-gap condition via inertia, and explicit 13-direction triangulation 1-skeleton `E`.
- Added exact `wh`/`wv` ranges (`[9985, 10071]` and `[10000, 10094]`), exact octahedron lower-link multiplicity definition with Banchoff (1967) and Fugacci--Landi--Varli (2020) citations, explicit scaled `LDL^T` Neumann/Weyl remainder bound, and DOIs for Davis--Kahan (1970) and Forman (1998).
- Corrected `(7,3)` and `(7,4)` `half_twist` eigenvalue scale to `5.84e5`, qualified untwisted layer-constancy as approximate, clarified `0`-based indexing, marked prior `10^4`--`10^7` entries as unarchived internal runs, and added `pdfauthor` and clean topical keywords.
- `evidence/verify.py` and `witnesses/c12_asymptotic_wz1e8_witnesses.json` are unchanged (byte-identical to 1.0.0).

## 1.0.0
- Initial release certifying 27 3D Morse-perfect modes on `T_{m,k} x C_{12}` over `(6,4)`, `(7,3)`, and `(7,4)` at interlayer coupling `wz_base = 10^8` (scale `10^20`).
