# Correction: Refutation of Unconditional n_0(2m) Bounds under A_3(C) >= n and Retained Half-Stratum Trimmed Sieve Polynomial Certificates

- **Author:** Henry Chan Jung (ORCID: `0009-0007-6512-3326`)
- **Version:** 1.0.2 (December 2026)
- **Concept DOI:** `10.5281/zenodo.25314351`
- **Superseded Version:** Version 1.0.1 (`10.5281/zenodo.25549070`)

## Summary of Correction

Theorems 1.1, 1.2, and 1.3 of Version 1.0.1 (`doi:10.5281/zenodo.25549070`), which claimed upper bounds on `n_0(2m)` for binary linear `[n, n - r, >= 3]` codes `C` with `A_3(C) >= n`, are **false**. Taking as parity-check columns the 255 nonzero vectors of a subspace `F_2^8` inside `F_2^16` together with the 8 unit vectors `e_9, ..., e_16` gives a binary linear `[263, 247, 3]` code with `A_3(C) = 10,795 >= 263`, proving `n_0(16) >= 264 > 164`; more generally, binary Hamming codes `[2^r - 1, 2^r - 1 - r, 3]` establish `n_0(r) = 2^r` for every `r >= 3`.

Version 1.0.2 withdraws all unconditional `n_0(2m)` claims and retains only the self-contained algebraic results (half-stratum Markov trimming Lemma 2.1, Example 2.2 arithmetic sign reversal `+56,674,672`, Proposition 2.3 shared-factor identity `3*alpha^2 - 2` at `D/n = 1/4`, and all shifted-variable exact-integer polynomial positivity certificates in Sections 3--6).

## Quick Verification

```bash
python3 -I -S -B -W error verification/verify_half_stratum_trimmed_sieve.py
python3 -O verification/verify_half_stratum_trimmed_sieve.py
python3 -I -S -B -W error verification/verify_half_stratum_trimmed_sieve.py --negative
```

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25641922
