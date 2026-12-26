## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## Third scrub pass — 2026-12-07

Packaging cleanup only; results unchanged.

- `verification/generate_strike7_artifacts.py` renamed to `verification/generate_oikos_artifacts.py`; the module docstring of the generator and of the verifier no longer carry the internal campaign ordinal. The two references in `paper/main.tex` were updated and the paper was recompiled (12 pages, unchanged).
- `\hypersetup` now carries `pdfauthor` and `pdftitle`, so the PDF file itself states the author and title. This is the only change to the rendered file.
- SHA-256 manifests recomputed.


## Provenance note — public re-issue, 2026-12-07

This record was re-issued after a security review of the public archive. The following
internal working identifiers were removed from the public package. No mathematical
claim, certificate, witness or verification result was changed.

- `README.md`: local tool path replaced by a plain `PATH` invocation.

All SHA-256 manifests inside the package were recomputed.
- `paper/main.pdf`: document properties (Title/Author/Subject/Keywords) set to match the record metadata, so the file itself carries the author. No recompilation; page content unchanged.

# Changelog

## 1.0.1 — 2026-12-02
- Archive only: internal process notes removed from the archive; the paper, results and checks are unchanged.

