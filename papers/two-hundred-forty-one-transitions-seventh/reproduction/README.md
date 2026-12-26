# Two Hundred Forty-One Transitions (1.0.5)

**Title:** Two Hundred Forty-One Transitions: Seventh Length-145 Macro-Block, Slope Crossing Above 247/121, and Tied +28 Whiplash  
**Author:** Henry Chan Jung (`0009-0007-6512-3326`)  
**Affiliation:** B2AGI · TRANSOPERABILITY  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**License:** CC-BY-4.0

## Contents
- `main.pdf` — 3-page A4 manuscript
- `main.tex` — LaTeX source
- `fig1_h171.png` — Figure 1 (`170 <= o <= 241` reset and pre-jump window dynamics)
- `verify_h171.py` — Standalone pure-stdlib exact verifier (`fractions.Fraction`, `math.comb`, `sys`; 0 `assert`, 0 `float`)
- `CITATION.cff` — Citation metadata (`type: article`)
- `CHANGELOG.md` — Version history
- `SHA256SUMS` — SHA-256 manifest for package contents

## Reproduction
Run either the full check, split-range mode (recommended; ~15 minutes single-core per half), or the fast tamper-detection check:

```bash
python3 -I -S -B verify_h171.py --part 1
python3 -I -S -B verify_h171.py --part 2
python3 -I -B -O verify_h171.py --part 1
python3 -I -B -O verify_h171.py --part 2
python3 -I -S -B verify_h171.py --negative-test
```

In v1.0.5, the `TRANSITIONS` table and Checks 1–5 in `verify_h171.py` are unchanged from v1.0.4 (prior SHA-256 `805358f7680282d78b954e6a310970e5cbb028c33c64de692423ef45c4b7b211`). A fast `--negative-test` flag was added that mutates the last row `m_241` from `5745` to `5746`, reports `tail_sum=5615 offset_bad=1 ok_tail=False`, and exits with code `1`. Verified split-range outputs from the identical Checks 1–5 logic (v1.0.1, byte-identical across both isolated modes) are:
- Part 1 (`slice=0:150`, `2/2 PASS`): stdout SHA-256 `74342f03d2b91d5727aa0186eb717b6028be691d01e1828fa418a6631956e89e`
- Part 2 (`slice=150:241` + Checks 3–5, `5/5 PASS`): stdout SHA-256 `ea1a166c6f705fbb987d1f5cc513def0044d96910df61a68d6edcba16f5e445f`
- Combined (`part 1` + `part 2`): stdout SHA-256 `e856045896389ebc66909caacd527164c32bfd72b66a57a875af6e62cdc460c2`

Concept DOI: https://doi.org/10.5281/zenodo.25536692  
Previous version (v1.0.4): https://doi.org/10.5281/zenodo.25626202

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25632956
