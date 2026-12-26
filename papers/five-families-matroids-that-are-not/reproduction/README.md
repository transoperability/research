# F7 and F7* are not 7-entropic: diagonal-pair forcing on M(K4) and related finite obstructions (Version 1.0.3)

**Author:** Henry Chan Jung  
**Affiliation:** B2AGI · TRANSOPERABILITY (https://www.transoperability.com/, https://www.transoperability.org/)  
**ORCID:** 0009-0007-6512-3326  
**Date:** December 25, 2026  
**Concept DOI:** `10.5281/zenodo.25547429`  
**Previous version (v1.0.2):** `10.5281/zenodo.25614958`

## Contents
- `paper.tex` — LaTeX source.
- `non7-entropic-f7-f7star-1.0.3.pdf` — Compiled PDF manuscript.
- `verify_non7_entropic.py` — Exact-integer companion verifier (standard library only, zero floats, zero asserts; includes PART 6 revision checks).
- `verify_non7_entropic.log` — Captured stdout of the companion verifier.
- `raw/Non7EntropicIdentities.lean` — Companion Lean 4 file formalizing finite identities only (no local Lean 4 CLI re-compilation is claimed in this revision; expected `#print axioms` output uses standard Lean axioms only with zero `sorryAx`).
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproducing Checks
```bash
python3 -I -B verify_non7_entropic.py
python3 -I -B -O verify_non7_entropic.py
python3 -I -B verify_non7_entropic.py --negative-check
python3 -I -B verify_non7_entropic.py --negative-check-part6
```

(Lean 4 CLI check, when Lean 4 is installed: `lean raw/Non7EntropicIdentities.lean`.)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618445
