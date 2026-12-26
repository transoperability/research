# Eight exact determinants of bordered Ehlich–Wojtas sign matrices and the constants of one sign update

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326

- `paper/main.pdf` — the paper (version `1.0.3`, 11 pages).
- `certificates/HadamardMaxDet3Mod4_0579.lean` — five Lean 4.35.0 declarations with `#print axioms` checks (not re-executed in Python-only sandbox).
- `verification/lean_scope.md`
- `verification/verify_hadamard_1step_amp_0579_20261206.py`
- `verification/verify_hadamard_0579_moments.py`
- `verification/verify_exact_ehlich_and_fixedpoint_v1.py` — pure-integer/rational verifier for exact Ehlich squared bounds $E_n^2$, Table 1 six-decimal ratios, and exact fixed points $T(u)=u$.

## Replay

Run from this folder:

- `python3 -I -B -O verification/verify_hadamard_1step_amp_0579_20261206.py`
- `python3 -I -B -O verification/verify_hadamard_0579_moments.py`
- `python3 -I -B -O verification/verify_exact_ehlich_and_fixedpoint_v1.py`
- `sh -c 'out=$("$HOME/.elan/bin/lean" -DwarningAsError=true certificates/HadamardMaxDet3Mod4_0579.lean 2>&1); rc=$?; n=$(printf "%s" "$out" | grep -c sorry); printf "rc=%d, %s sorry\n" "$rc" "$n"; [ "$rc" -eq 0 ] && [ "$n" -eq 0 ]'`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25260457

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623300
