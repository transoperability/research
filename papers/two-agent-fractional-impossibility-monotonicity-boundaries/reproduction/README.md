# Two-Agent Fractional Impossibility and Monotonicity Boundaries for Indivisible Goods

Companion reproduction archive for:

- **Title:** Two-Agent Fractional Impossibility and Monotonicity Boundaries for Indivisible Goods
- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`, `https://www.transoperability.com`)
- **Date:** January 1, 2027
- **Version:** 1.0.0
- **Pages:** 6 pages (A4)
- **PDF SHA-256:** `67bbb1735dc1027080ead61ed72c471381de6c7954a48482e821678e9a7bd127`
- **Source (`paper/main.tex`) SHA-256:** `90c94621c66c17280aa39de4e391a41e549d1516bf9569276534ffb68f42afa9`

## Archive Contents

- `paper/two-agent-fractional-impossibility-monotonicity-1.0.0.pdf` — compiled A4 manuscript (6 pages; byte-identical to the standalone PDF)
- `paper/main.tex` — LaTeX source
- `verification/verify_fair_monotonicity.py` — pure-integer Python verifier (`sys` only; zero floating point)
- `CITATION.cff` — machine-readable citation metadata
- `CHANGELOG.md` — release notes for v1.0.0
- `SHA256SUMS` — SHA-256 manifest for all archive files

## Reproducing Verification Results

Run from the top directory of the extracted archive with no arguments:

```bash
python3 -I -B verification/verify_fair_monotonicity.py
python3 -I -B -O verification/verify_fair_monotonicity.py
```

Both invocations produce identical output and exit with status `0`, certifying `CHECK1` through `CHECK4`. Passing `--negative 1` through `--negative 4` verifies tamper rejection (exit status `1`); unknown arguments exit with status `2`.

## AI Tools Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.


Updated PDF SHA-256: `67bbb1735dc1027080ead61ed72c471381de6c7954a48482e821678e9a7bd127` (6 pp. A4)
Updated `paper/main.tex` SHA-256: `ee1c845c196e1ae22ffc1aea5a152c1f3099bffacd5347cb83b4895ffbcffb40`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25867737

## Final deposited PDF

The deposited file paper/two-agent-fractional-impossibility-monotonicity-1.0.0.pdf was typeset again with its version DOI on page 1: 104017 bytes, SHA-256 67bbb1735dc1027080ead61ed72c471381de6c7954a48482e821678e9a7bd127. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
