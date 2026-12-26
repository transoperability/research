# Mod-177147 Cubic Perturbation Law, Exact Valuation v3(y41920) = 10, and the Five-Level Excess-5 Valuation Cascade

Version 1.0.4 (December 25, 2026) — Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Websites: https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`, `paper/main.pdf`, `paper/fig_mod177147_exc5.pdf`
- `verification/verify_mod177147_exc5.py` — standalone read-only Python 3.9+/3.12+ exact verifier (`37/37` checks, `DIFF=0`, 4 read-only negative-control mismatch counts printed on every replay, `--negative` / `--mutate 1|2|3` exit `1`, unknown arguments exit `2`)
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`

## Quick Reproduction
```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error verification/verify_mod177147_exc5.py
python3 -I -S -B -O -W error verification/verify_mod177147_exc5.py
```
Expected stdout SHA-256: `bfc45764db06dd1574c0e37ef0187dad3535af50d925878758d011a52f1b6544`.

## AI Disclosure
Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI: https://doi.org/10.5281/zenodo.25409616 · Previous versions: v1.0.3 (https://doi.org/10.5281/zenodo.25603522), v1.0.2 (https://doi.org/10.5281/zenodo.25552926)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25631516
