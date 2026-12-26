# Recursive teaching in VC dimension two (Version 1.0.5)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Date: 21 December 2026
Previous version: 10.5281/zenodo.25376913 (Version 1.0.4; earlier: 10.5281/zenodo.25340501, v1.0.2; 10.5281/zenodo.25325909, v1.0.0)

## Contents
- `paper/main.tex` — LaTeX source of the integrated manuscript
- `paper/main.pdf` — Compiled PDF (3-pass `pdflatex`, Producer: `pdfTeX-1.40.24`, CreationDate: `Mon Dec 21 09:38:21 2026 UTC`, 8 pages; exact SHA-256 recorded in `RUN_RECORD.txt`)
- `verification/verify_flag09_rtd.py` — Unified exact-integer zero-float pure-stdlib verifier (Warmuth class, n=3 even parity, exhaustive n=3 `(3,6)` bound, Lemma 2 parity collapse, negative controls 3/3)
- `verification/verify_rtd_vc2_complement.py` — Complement verifier checking all 254/254 nonempty subclasses of `{0,1}^3` with `VCD <= 2` (including `|C| = 7`) and the set-level parity collapse check
- `verification/verify_warmuth_subclasses.py` — Exhaustive 1,023-subclass check for Warmuth's class
- `verification/triangle_parity.py`, `control_no_side.py`, `locus_16row_control.py`, `parity_exact_locus_audit.py`, `parity_exact_structure.py` — Parity-obstruction companion scripts
- `CHANGELOG.md` — Version history (`1.0.0` → `1.0.2` → `1.0.4` → `1.0.5`)
- `RUN_RECORD.txt` — Build provenance (`pdfinfo`-extracted) and replay record
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — SHA-256 digests of all package files (excluding `SHA256SUMS`)

## Quick replay
```bash
sha256sum -c SHA256SUMS
python3 -I -B -W error verification/verify_flag09_rtd.py
python3 -I -B -O -W error verification/verify_flag09_rtd.py
python3 -I -B -W error verification/verify_rtd_vc2_complement.py
python3 -I -B -O -W error verification/verify_rtd_vc2_complement.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25482828
