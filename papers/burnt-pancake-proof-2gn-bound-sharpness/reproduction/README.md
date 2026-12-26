# A Burnt-Pancake Proof of the 2g_n Bound, Sharpness Threshold n=5, and Two-Strip Family Count

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326`)
- **Web:** `transoperability.com` · `transoperability.org`
- **Version:** `1.0.0` (26 December 2026)
- Companion note to baseline `doi:10.5281/zenodo.24982815` (concept `doi:10.5281/zenodo.24706620`).

## Attribution
The bound `d(pi) <= 2 g_n(pi)` is due to Fischer and Ginzinger (ESA 2005, LNCS 3669, 415-425, `doi:10.1007/11561071_38`), and the stacks with no one- or two-flip gap reduction were classified by Valenzano and Yang (SoCS 2017, Theorem 5.2). This note gives an alternative proof through signed strip contraction to `B_g`, records the `n=5` sharpness threshold, and counts the two-strip family `F_{n,2}` (`C(n-3, 2)`).

## Contents
- `paper/main.tex` — LaTeX manuscript
- `paper/main.pdf` — Deterministically compiled PDF
- `verification/verify.py` — Standalone pure-integer verifier (`S_2..S_8`, `BF_1..BF_5`, `F_{n,2}`)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproducibility
```bash
python3 -I -B verification/verify.py
```

## AI Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25643851
