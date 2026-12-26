# Clean-Room Build and Verification Record (v1.0.1)

- **Concept DOI:** `10.5281/zenodo.25071301`
- **Published Baseline DOI (v1.0.0):** `10.5281/zenodo.25071302`
- **Version:** `1.0.1`

## Verification Summary

- `verification/verify.py` (byte-identical to v1.0.0): `ONE_PAW_PASS` (`targets=64`, `passes=36`, `rejects=28`, `graphs=75`, `comparisons=4800`, `universal_paws=12`, `other_max=22`, `contractions=64`), `0-byte diff` under `-I -B` vs `-I -B -O`.
- `verification/verify_isomorphism_and_hstar.py`: `ONE_PAW_COMPANION_PASS` (`iso_classes=1+2+4+11=18`, `paw_orbit=12(aut=2,iso=1)`, `hstar_charpoly=1,-2,-1,1`, `hstar_4pt_det=4/4`, `hstar_indep=75/75`, `hstar_cliques=6/6`, `example_ok=1/1`, `k1_3to4=64/64`, `zero_pad_scale=64/64`, `zero_pad_truth=64/64`, `ast_clean=1`), `0-byte diff` under `-I -B` vs `-I -B -O`.
- Release PDF compiled from paper/main.tex with Tectonic.
- Formalization disclosure: analytic proofs paired with exact integer Python verification; no Lean 4 formal proof files included.
