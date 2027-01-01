# Cyclic tiling certificates and spectra

| Check | Result |
| --- | --- |
| Order 120 divisibility cases | 24 two-prime and 9 three-prime exclusions |
| Order 180 divisibility cases | 32 two-prime and 12 three-prime exclusions |
| Archived folded formula and proof pairs | 54 DRAT replays |
| Arithmetic records | 2 matched to Lean statements |
| Table 1 exclusions at orders 1050, 2310, 6300 | 3 regenerated CNFs and 3 verified DRAT refutations |
| Exact Vuza spectra at orders 72, 108, 120, 144, 180, 180 | 6, including both factors of an order-180 canon |
| Controls | 1 periodic tiling accepted and 3 alterations rejected |

The folded multiset search establishes the divisibility exclusions. Lean verifies the case counts and two arithmetic statements. The result at orders 120 and 180 also follows from Łaba and Londner's Corollary 6.2. The archived folded DRAT pairs provide an additional replay. The Table 1 checks compare every stored clause against the exact-cover and aperiodicity construction before checking the proof.

Run from the archive root with Lean 4.35.0, Python 3 and `drat-trim` on the executable search path.

```sh
lean -DwarningAsError=true verification/CovenMeyerowitzSoundness.lean
python3 -I -B -O verification/verify_musica_vuza.py
```

The 2,052 classes in the first order-180 row of Table 2 are up to translation, with 136 up to affine equivalence. Independent certification of that enumeration, a checked refutation for the fourth Table 1 candidate at order 27,225 and a standalone case certificate at order 360 remain outside this archive.
