# Weighted basis covers through rank five and for paving matroids

Version: 1.0.1 (January 1, 2027)

Henry Chan Jung  
B2AGI · TRANSOPERABILITY  
ORCID 0009-0007-6512-3326  
www.transoperability.com

Prior public versions: v1.0.0 (10.5281/zenodo.25850804), concept 10.5281/zenodo.25850803.

## Contents
- `paper/main.pdf` — Compiled A4 manuscript.
- `paper/main.tex` — LaTeX source (reproducible with `SOURCE_DATE_EPOCH=1700000000 pdflatex`).
- `checks/check.py`, `checks/check.log` — Rank-five equality and quantitative checks on six example matroids.
- `checks/constants.py`, `checks/constants.log` — Endpoint table computation (p. 28).
- `checks/direct.py`, `checks/direct.log`, `checks/entry.csv` — Selected paving examples, six-mark cover list, and the p. 29 hypothesis-dropped obstruction.
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
From the top directory of this archive (standard Python 3.10 or later; no network connection required):

```bash
sha256sum -c SHA256SUMS

python3 -I -B -W error checks/check.py | diff -u checks/check.log -
python3 -I -B -O -W error checks/check.py | diff -u checks/check.log -

python3 -I -B -W error checks/constants.py | diff -u checks/constants.log -
python3 -I -B -O -W error checks/constants.py | diff -u checks/constants.log -

python3 -I -B -W error checks/direct.py | diff -u checks/direct.log -
python3 -I -B -O -W error checks/direct.py | diff -u checks/direct.log -
```

Each script also supports `--negative` (must exit with code `1` by failing a core assertion) and rejects unknown command-line arguments with exit code `2`.

The checks provide concrete examples and sanity checks, not a proof by exhaustive enumeration.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25858727

## Final deposited PDF

The deposited file paper/main.pdf was typeset again with its version DOI on page 1: 205421 bytes, SHA-256 6f4df8b44c726c5609f2c8a006d114d920b46e3bebe2e1b74b0d6fd983c41b03. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
