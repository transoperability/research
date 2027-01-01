# Sharp Phase Transitions, Whitened Virtual-Gram Transfer, and Singular-Phase Clark Compression for Multi-Mode Cauchy-Pick Kernels (1.0.1)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326
URL: https://www.transoperability.com
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT
Prior released version: 1.0.0 (https://doi.org/10.5281/zenodo.25406452)

## Contents
- `INTAKE-W2-B01_1.0.1.pdf`: compiled A4 paper.
- `main.tex`: complete LaTeX source (`pdflatex`).
- Module 1 (unaltered): `SharpPairBlindObstructionPhaseDiagram.lean`, `verify_sharp_pair_blind_obstruction_phase_diagram.py`.
- Module 2 (unaltered): `WhitenedLocalizedVirtualGramTransfer.lean`, `verify_whitened_localized_virtual_gram_transfer.py`.
- Module 3 (unaltered): `SingularPhaseEvenOddClarkCompression.lean`, `verify_singular_phase_even_odd_clark_compression.py`.
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Quick Replay
```bash
sha256sum -c SHA256SUMS
python3 -I -B verify_sharp_pair_blind_obstruction_phase_diagram.py
python3 -I -B verify_whitened_localized_virtual_gram_transfer.py
python3 -I -B verify_singular_phase_even_odd_clark_compression.py
```
Negative controls: `--negative 1`, `--negative 2`, `--negative 3` (Module 1) and `--negative` (Modules 2–3), each exiting with code `1`.

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25871666

## Final deposited PDF

The deposited file INTAKE-W2-B01_1.0.1.pdf was typeset again with its version DOI on page 1: 103036 bytes, SHA-256 2ab47344b02e15bdc6c050e77c0a5e5ca2c1dcbe637daeb34efb7dbc9d5713a3. CHANGELOG entries about removing a page-1 DOI line describe the reviewed candidate. SHA256SUMS lists the deposited bytes.
