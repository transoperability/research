# Exact second arc of the Report-B evaluation-ambiguity boundary

Version: `1.0.3` (January 2, 2027)
Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326 · `www.transoperability.com`
Target source: Cheng-You Ho, *"Scaling Laws for Evaluation Ambiguity in AI Control"*, arXiv:2612.48776v1 (`[cs.AI; cs.LG]`, submitted December 30, 2026).

## Contents
- `paper.pdf` — Compiled standalone A4 manuscript (5 pages).
- `paper.tex` — LaTeX source.
- `verify_ho_2612_48776_ai_control.py` — Pure-Python exact-integer verifier (standard library `sys` only, zero floating point, integer floor division and remainder only).
- `verify_ho_2612_48776_ai_control.c` — Strict ISO C99 integer-arithmetic counterpart.
- `ho_2612_48776_ai_control_formal.lean` — Pure `Init` Lean 4.35.0 file containing 22 integer-algebra identities underlying Theorems 1–4 (margin, ratio, and tower-algebra identities; no `sorry`, no custom axioms). Does not formalize the probabilistic limit statements themselves; not compiled in this environment.
- `RUN_RECORD.txt` — Verification execution record.
- `CITATION.cff` — Citation metadata (no top-level `doi:` prior to release).
- `CHANGELOG.md` — Release history.
- `SHA256SUMS` — SHA-256 manifest for all root files.

## Reproduction
Run from the unpacked top folder with no arguments:
```bash
python3 -I -B verify_ho_2612_48776_ai_control.py
python3 -I -B -O verify_ho_2612_48776_ai_control.py
sha256sum -c SHA256SUMS
```
Both Python invocations produce byte-identical stdout:
`03e5702d302af6711c8a283214cfb70ad20d2566f39cac3be711a2caa865c8bf`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25874139
