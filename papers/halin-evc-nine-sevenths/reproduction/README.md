# A 13-Vertex Halin Graph with Eternal Vertex Cover Ratio 9/7

Author: Henry Chan Jung / B2AGI · TRANSOPERABILITY (www.transoperability.com · www.transoperability.org, ORCID 0009-0007-6512-3326)
Version: 1.0.1

## Contents
- `halin-evc-nine-sevenths-1.0.1.pdf` — Typeset preprint (A4)
- `halin-evc-nine-sevenths-1.0.1.tex` — LaTeX source
- `verification/` — Exact Python verifier, C99 port, independent solver, Lean 4 certificate file, and bundled outputs
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -S -B -W error verification/verify_babu_ghosal_simoes_2612_38653.py
python3 -I -S -B -W error -O verification/verify_babu_ghosal_simoes_2612_38653.py
```
Expected result: `SUMMARY passed=60 failed=0 total=60 FNV1A_64=c2ce066992c2ab31`, `VERDICT PASS_ALL`, zero stderr, byte-identical output between standard and `-O` modes. Negative controls: `--negative` (`1,2,3`) and `--mutate` (`1,2,3,4`) exit `1`; unknown flags exit `2`.

## Scope
- `H_13` (`CAT(2,3,1,3)`, `t=4`, `l=9`): unique `mvc=7`, `evc_S=evc_M=9`, ratio `9/7`.
- Checked range: `n <= 16` (`2,523` Halin graphs in source package; independent bundled output covers all `207` Halin graphs on `n <= 13`); `n = 18` was not searched.
- Lean 4 checks arithmetic identities and finite certificates via `decide`; it does not check planarity. Game lower bounds for general `k` are proved by hand only.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25620716
