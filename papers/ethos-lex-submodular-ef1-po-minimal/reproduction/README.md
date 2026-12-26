# Weak and ordinary Pareto optimality under EF1 on six goods

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, Seoul, Republic of Korea, ORCID: `0009-0007-6512-3326`)
- **Web:** `https://www.transoperability.com/` · `https://www.transoperability.org/`
- **Version:** `1.0.5` (December 2026)
- **Concept DOI:** `10.5281/zenodo.24705146`
- **Previous Public Version (1.0.4) DOI:** `10.5281/zenodo.25615505`

## Archive Contents

- `paper/main.pdf` — compiled paper (12 pages, byte-identical to standalone `submodular-ef1-po-six-goods-1.0.5.pdf`).
- `paper/main.tex` — self-contained LaTeX source.
- `verification/verify_ties_and_goods.py` — integer-only, standard-library, `-O`-immune verifier (19/19 checks covering Propositions 2–3 and Lemma 4, including $m=3$ and $m=9$ extensions).
- `verification/verify_submod_ef1_po.py` — exact-Fraction, standard-library, `-O`-immune verifier (4/4 witnesses, 13/13 Farkas refutation systems, 2,064 exact rational duals, and full DIMACS clause-and-terminator verification).
- `verification/submod_farkas_certs.json` — exact rational Farkas multiplier records (2,064 exclusions across 13 systems).
- `witnesses/submod_witnesses.json` — explicit integer valuation tables (`m6_123_po_min`, `m6_222_po_min`, `m7_34_po_min`, `m8_35_weak_pareto_example`).
- `certificates/*.cnf`, `certificates/*.drat` — 13 DIMACS CNF inputs and DRAT traces for Table 5.
- `RUN_RECORD.md` — full local dual-mode execution log, negative/mutation/CLI-rejection checks, and build metadata.
- `CHANGELOG.md` — version history (`1.0.0` → `1.0.5`).
- `CITATION.cff` — citation metadata (Concept DOI and previous version DOI in `identifiers`; unminted version DOI and `date-released` omitted).
- `SHA256SUMS.txt` — SHA-256 checksums for all files in this archive (`sha256sum -c SHA256SUMS.txt`).

Note: The historical certificate generator `build_submod_certs.py` (which invoked OR-Tools, PySAT, Kissat, and `drat-trim`) remains archived in v1.0.2 (`doi:10.5281/zenodo.24978149`). This Version 1.0.5 replay bundle ships exclusively portable, standard-library, read-only Python verifiers.

## Replay

Run from this directory:

```bash
sha256sum -c SHA256SUMS.txt

python3 -I -S -B -W error verification/verify_ties_and_goods.py
python3 -O -I -S -B -W error verification/verify_ties_and_goods.py

python3 -I -S -B -W error verification/verify_submod_ef1_po.py
python3 -O -I -S -B -W error verification/verify_submod_ef1_po.py
```

Negative, mutation, and unknown-flag controls (`--negative` and `--mutate` exit `1`; `--bogus` exits `2`):

```bash
python3 -I -S -B -W error verification/verify_ties_and_goods.py --negative
python3 -I -S -B -W error verification/verify_ties_and_goods.py --mutate 1
python3 -I -S -B -W error verification/verify_ties_and_goods.py --bogus

python3 -I -S -B -W error verification/verify_submod_ef1_po.py --negative
python3 -I -S -B -W error verification/verify_submod_ef1_po.py --mutate 1
python3 -I -S -B -W error verification/verify_submod_ef1_po.py --mutate 2
python3 -I -S -B -W error verification/verify_submod_ef1_po.py --bogus
```

Optional Boolean DRAT trace replay (requires `drat-trim` on `PATH`):

```bash
for c in certificates/*.cnf; do drat-trim "$c" "${c%.cnf}.drat" || exit 1; done
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25650193
