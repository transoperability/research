# Exact All-Order Integrability Obstruction and the Stiff-EoS Case kappa = 1 for Resistive Electromagnetic Fields on a Bjorken Background

- **Version:** 1.0.1 (December 24, 2026)
- **Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · https://www.transoperability.com/ · https://www.transoperability.org/ · ORCID 0009-0007-6512-3326
- **Subject:** Nuclear Theory (`nucl-th`), High Energy Physics (`hep-ph`)

## Contents

- `paper/main.tex` — LaTeX manuscript source.
- `paper/main.pdf` — Compiled A4 manuscript.
- `verification/verify_resistive_bjorken_a.py` — Primary exact verifier (`16/16 PASS`, `AST_VIOLATIONS=0`).
- `verification/verify_resistive_bjorken_b.py` — Secondary exact verifier (`8/8 ALL_PASS`).
- `verification/check_independent_resistive_bjorken.py` — Independent exact Taylor-jet checker (`ALL CHECKS PASS`).
- `verification/replay_resistive_bjorken.c` — Independent C replay (`gcc -O2 -Wall -Wextra -Werror`, `OVERALL=PASS`).
- `proof_files/ResistiveBjorken.lean` — Companion Lean 4 file (integer/polynomial identities only; reference).
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -S -B -W error verification/verify_resistive_bjorken_a.py
python3 -I -S -B -W error verification/verify_resistive_bjorken_b.py
python3 -I -B verification/check_independent_resistive_bjorken.py
gcc -O2 -Wall -Wextra -Werror verification/replay_resistive_bjorken.c -o replay && ./replay && rm -f replay
pdflatex -interaction=nonstopmode paper/main.tex   # run 3 passes
sha256sum -c SHA256SUMS
```

Concept DOI: https://doi.org/10.5281/zenodo.25580241
Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25580242

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25615049
