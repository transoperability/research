# Run Record

## Environment & Determinism Check

- Version: `1.0.1` (`2026-12-25`)
- Concept DOI: `10.5281/zenodo.25613880` (supersedes v1.0.0 `10.5281/zenodo.25613881`)
- Script: `evidence/verify_lieb_oxford_scalar.py`
- Command (standard): `python3 -I -S -B -W error evidence/verify_lieb_oxford_scalar.py` (exit `0`, stderr `0` B)
- Command (optimized): `python3 -I -S -B -O -W error evidence/verify_lieb_oxford_scalar.py` (exit `0`, stderr `0` B)
- Byte difference between standard and optimized outputs: `0` bytes (`EXACT_MATCH: True`)

### Exact Output

```text
LIEB-OXFORD SCALAR VERIFIER v1.0.1 | arXiv:2612.19596v2 [physics.chem-ph]
AST_VIOLATIONS=0
CHECKS_PASSED=625
PI_CERT_9DIGITS=True
G2_GAP_EXCEEDS_1_100=True
G1_GAP_EXCEEDS_1_40=True
N2_R_MAX=4/3
N3_R_MAX_LT_738_1000=True
N4_R_MAX=4194304/8281845
SHA256_PREFIX=df067b36
STATUS=ALL_PASS
```

## Negative, Mutation & CLI Checks

- `--negative`: exit `1` (`FAIL: NEGATIVE_CHECK_REJECTED: R_3(1) = 1/2 != 1`)
- `--mutate 1`: exit `1` (`FAIL: P1_exact_inflection_poly_4s3_4s2_minus_5`)
- `--mutate 2`: exit `1` (`FAIL: P2A_g2_bin_0_strict_cert`)
- `--mutate 3`: exit `1` (`FAIL: P3_M_bal_cubed_ge_16_3_for_N3`)
- `--mutate 4`: exit `1` (`FAIL: P4_universal_all_N_ge_3_ceiling_pi_over_4_lt_0_786`)
- `--bogus`: exit `1` (`FAIL: UNKNOWN_FLAG: --bogus`)

## LaTeX Build

- 3-pass `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (US Letter, 7 pages, 320,761 bytes, 0 warnings, 0 overfull boxes, 0 underfull boxes, 0 undefined references).

## Release build

- Released version: 1.0.1, https://doi.org/10.5281/zenodo.25618409
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
