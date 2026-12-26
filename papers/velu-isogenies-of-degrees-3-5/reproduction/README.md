# Exact Velu isogenies in degrees three, five and seven

Exact arithmetic for three Velu quotients of a curve over the field with 419 elements, with point counts, invariants, and two ordered paths obeying the stated finite checks. The examples concern the stated small field.

## Replay

From the extracted directory, check `shasum -a 256 -c SHA256SUMS` and run the following commands. Optional solver-dependent steps require the tools shown.

- `python3 -I -B -O verify_csidh_velu_exact.py`
- `python3 -I -B -O verification/independent_recheck.py`

Formal checks use Lean 4.35.0; the kernel imports only Lean 4's core prelude (Init), no Mathlib. Check these files separately:
- `CsidhVeluKernel.lean`

## Reference

https://aghitza.github.io/publications/translation-velu.pdf

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25292474
