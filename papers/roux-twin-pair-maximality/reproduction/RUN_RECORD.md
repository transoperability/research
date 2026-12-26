# Reproducibility and Build Record (v1.0.3)

- **Date (UTC)**: 2026-12-23
- **Version**: 1.0.3 (Previous version DOI: `10.5281/zenodo.25548022`; Concept DOI: `10.5281/zenodo.25301317`; prior v1.0.1 `10.5281/zenodo.25322630`; v1.0.0 `10.5281/zenodo.25301318`; baseline Concept DOI: `10.5281/zenodo.24729153`, baseline v1.0.1 `10.5281/zenodo.24980947`)
- **Update trigger**: Post-release review (DOI lineage correction, Roux/Colbourn–Martirosyan–van Trung–Walker citations, verifier coverage expansion, 1-based NC1 comment/error alignment)
- **Python**: Python 3.9+ compatible (pure-integer standard library only; `bin(x).count("1")` instead of `int.bit_count()`)
- **Verifier**: `verification/verify.py` (SHA-256 `f3eb4ba96732c27e5d8d23fe28db682503cd5131244ff191818eddc2ec4e6f1b`)

## Verification Runs

### 1. Normal Mode (`python3 -I -S -B -W error verification/verify.py`)
```
ROUX_TWIN_PASS m2_exts=6 pairs=3 n29_ext_sols=0 broken_65=15 broken_66=1 sym_66_ca3=True n22_sym_ext_pairs=1 neg_ctrl=2 ast=0/0/0/0/0/0/0
```

### 2. Optimized Mode (`python3 -I -S -B -O -W error verification/verify.py`)
```
ROUX_TWIN_PASS m2_exts=6 pairs=3 n29_ext_sols=0 broken_65=15 broken_66=1 sym_66_ca3=True n22_sym_ext_pairs=1 neg_ctrl=2 ast=0/0/0/0/0/0/0
```
- `diff` between normal and `-O` mode outputs: **0 bytes** (stderr empty in both modes, exit code `0`).

## Build

- Typeset with 2-pass `pdflatex` (4 pages, 0 warnings, 0 errors, 0 overfull/underfull boxes).

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25601892
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
