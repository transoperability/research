# Mapping: MATHEMATICA_BERLEKAMP_V21

STATUS: COMPLETE

The order-137 certificate establishes `G_137 <= 1609`. The uniform bound below `1.00451` uses the earlier order-1–289 bounds and Hadamard existence at every positive multiple of four through 2,000, as stated in the manuscript.

## Claim -> Artifact -> Verifier Bijection

| Claim | Mathematical Object | Code / Certificate / Lean Symbol | Expected Pass Signal |
|---|---|---|---|
| `C1` | `n = 137 <= 1609` via Djokovic-Kotsireas / Seberry `H_{140}` Goethals-Seidel `3`-del `(R=(61,131,137), D=(55,119,125))`, `120`-row integer Farkas `T=1611` (`K=13, sig=-1`), `T=1613` (`|Z[49]|=22 => rows>=5=37>7`), `T=1615` (`rhs=-508934<0`), `T>=1617` (`K<0`), algebraic cutoff `2a^2 +- |a| > 13` (`|a|>=3`), `positive_control` greedy witness + 3 `negative_controls` | `witnesses/n137_farkas_1609.json`, `verification/verify_berlekamp_v21.py` (`CHECK-1`..`CHECK-4`), `verification/BerlekampConstant_v21.lean` (`gs_residual_quad_cutoff`, `n137_1609_lt_n121_1337`) | `VERIFIED_OK_V21 lt_1_00451=True peak=(121,1337) n137<=1609 rhs_sum=-10022` + `does not depend on any axioms` |
| `C2` | Bit-packed `H_{668}, H_{716}` + algebraic `H_{704} = H_{16} x Paley-I(43)`, `H_{732} = CW(T_3) x W(61)` (`GF(11^4)`) Hadamard checks + `3` bit-flip `negative_controls`; dense `290..2000` scan peak `(293, 5037) < (121, 1337)` (assuming known `H_{4m<=2000}` per `arXiv:2610.27175v3`); dyadic Lean theorem (`251/250`) for the stated rounded-order premise | `witnesses/hadamard_668_716_bits.json.gz`, `verification/hadamard_helpers.py`, `verification/verify_dense_tail.py`, `verification/BerlekampConstant_v21.lean` (`n713_H716_lt_121`, `n729_H732_lt_121`, `n701_H704_lt_121`, `dense_293_lt_121`, `dyadic_tail_lt_121`) | `VERIFIED_OK_DENSE_TAIL H668_704_716_732=ALL_OK ... negative_controls=4/4` + `dyadic_tail_lt_121` (`[propext, Classical.choice, Quot.sound]`) |
| `C3` | Exact `Fraction` + Lean `Init` check of bundled `BerlekampConstant_v20.lean` (`1..289`, supplied table entries): the supplied upper-bound entries for `n in [1..289]` other than `137` meet the normalized threshold. The scan checks the arithmetic, while the bound on each board order is a separate premise | `verification/BerlekampConstant_v20.lean`, `verification/verify_dense_tail.py`, `verification/verify_berlekamp_v21.py` (`CHECK-5`), `verification/BerlekampConstant_v21.lean` (`v21_strictly_below_1_00451_and_v20`), `witnesses/n137_farkas_1609.json` | `v21_strictly_below_1_00451_and_v20` (`does not depend on any axioms`) + `all_n_ne_137_le_1337_121=True` |
