# Run record — version 1.0.2, 17 December 2026

Fresh unpack of `gaia-diffusion-persistence-cubical-1.0.2.zip` into an empty folder.

| Step | Result | Last line |
| --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS | 19/19 OK; the file set equals the list |
| /usr/bin/python3 -I -B verification/verify_cubical_persistence_v2.py | PASS | VERIFIED_GAIA_CUBICAL checks=17 fails=0 grids=7 modes=133 iso_one_to_one=True deg_fam=OK golden_fam=OK uniform_simplicity=OK baseline_checks=1 rejection_checks=4 |
| /usr/bin/python3 -I -B -O verification/verify_cubical_persistence_v2.py | PASS | Identical byte-for-byte output (`diff` exit 0) |
| /usr/bin/python3 -I -B verification/verify_cyclotomic_simple_spectrum.py | PASS | CYCLOTOMIC_SPECTRUM_PASS prime_checks=174 table_checks=7 common_divisor_checks=48 composite_rough_checks=45 negative_controls=2 |
| /usr/bin/python3 -I -B -O verification/verify_cyclotomic_simple_spectrum.py | PASS | Identical byte-for-byte output (`diff` exit 0) |
| /usr/bin/python3 -I -B verification/verify_cubical_persistence_20261203.py | PASS | VERIFIED_GAIA_CUBICAL checks=13 fails=0 grids=7 modes=133 deg_fam=OK baseline_checks=1 rejection_checks=4 |
| pdflatex -interaction=nonstopmode main.tex (x3) | PASS | 19 pages, 0 warnings, 0 errors, 0 overfulls |
| verification/CubicalDiffusion_v2.lean | NOT_EXECUTED (v1.0.1 Lean 4.35.0; Lean 4 not installed in 1.0.2 build VM) | — |
