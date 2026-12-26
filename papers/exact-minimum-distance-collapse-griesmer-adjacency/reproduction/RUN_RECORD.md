# Run record — version 1.0.3, 25 December 2026

Verification of the Version 1.0.3 bundle (`circular-general-t-1.0.3.zip`).

| Step | Result | Last line |
| --- | --- | --- |
| sha256sum -c SHA256SUMS | PASS | 7/7 OK |
| verification/verify.py (`-I -S -B -W error` and `-O`) | PASS | CIRCULAR_GENERAL_T_PASS rep=8 plateau=30 t1_ex=1 t1_k4=1 t2_caps7=120 t2_k4_caps=15 plotkin=8 unequal=10 (byte-identical, stderr 0 bytes, stdout SHA-256 `ae33173f0e43b1c2eccc1a8a11bcd94acd076783fb15b3f355f7b16493f2cb40`) |
| verification/verify.py `--negative 1` | PASS (exit 1) | NEGATIVE_CAUGHT mode=1: repetition [3,1,3] falsely claimed valid at t=1 |
| verification/verify.py `--negative 2` | PASS (exit 1) | NEGATIVE_CAUGHT mode=2: perturbed unequal-block code rejected at t=2 |
| Invalid CLI flags (`--bogus`, `--negative`, `--negative 3`, `extra`) | PASS (exit 2) | usage: verify.py [--negative 1\|2] |
| pdflatex paper/main.tex (3 passes) | PASS | Output written on main.pdf (4 pages, 138101 bytes, SHA-256 `1cdae080f0f6bbd53d907ebcd07b01c32fa3440815e1007dc321e7e55ada6b22`) |

## Prior release record

- Previous released version: 1.0.2, https://doi.org/10.5281/zenodo.25601853
- Prior version: 1.0.1, https://doi.org/10.5281/zenodo.25547702 (v1.0.0: https://doi.org/10.5281/zenodo.25308930)
- Concept DOI: https://doi.org/10.5281/zenodo.25308929
- Baseline (`t=2`) Concept DOI: https://doi.org/10.5281/zenodo.24880932

## Release build

- Released version: 1.0.3, https://doi.org/10.5281/zenodo.25628977
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
