# Run Record (1.0.9)

- Date (KST): 2026-12-26
- Version: 1.0.9 (revision of v1.0.8, `doi:10.5281/zenodo.25638759`; Concept DOI: `doi:10.5281/zenodo.24706570`)
- Scope: added citation and status updates for Yaqiao Li's preprint (`arXiv:2612.36871v1`, 22 Dec 2026) in Abstract, Introduction, Section 6, `PREDICTIONS.md`, and `certificates/mapping_efx4_m10_v1.md`; removed uncited reference with mismatched DOI (`10.5281/zenodo.24978739`); updated Page 1 house block (`www.transoperability.org`, removed self-DOI line, cleaned `pdfkeywords`); added EFX/EFX0 clarification sentence after Proposition 5; deduplicated `README.md` archive DOI lines; updated `CITATION.cff`; fixed raw docstring in `witnesses/verify_efx4_m10_20261201.py`.
- Verification checks performed on v1.0.9:
  - `python3 -I -B -W default witnesses/verify_efx4_m10_20261201.py` -> `rc=0`, `stderr=0 B`, `ALL STANDALONE VERIFICATIONS PASSED`
  - `python3 -I -B -W default witnesses/verify_pinned_classification_20261214.py` -> `rc=0`, `stderr=0 B`, `PINNED_CLASSIFICATION_PASS`
  - `python3 -I -B -W default witnesses/verify_m6_cover_and_efx_switch_20261214.py` -> `rc=0`, `stderr=0 B`, `M6_COVER_AND_EFX_SWITCH_PASS`
  - `python3 -I -B -W default witnesses/verify_strictly_positive_obstruction_20261215.py` -> `rc=0`, `stderr=0 B`, `STRICTLY_POSITIVE_OBSTRUCTION_PASS`
  - `python3 -I -B -W default witnesses/verify_global_min_cover_and_general_m_20261215.py` -> `rc=0`, `stderr=0 B`, `POS_SWITCH_GENERAL_PASS`
  - `python3 -I -B -W default witnesses/verify_m7_binary_min_cover_20261215.py` -> `rc=0`, `stderr=0 B`, `ALL M=7 BINARY COVER VERIFICATIONS PASSED`
  - LaTeX 3-pass build: `pdflatex -interaction=nonstopmode main.tex` (17 pages, 415,340 bytes, 0 errors, 0 undefined references/citations, 0 overfull hboxes).

## Release build

- Released version: 1.0.9, https://doi.org/10.5281/zenodo.25644346
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
