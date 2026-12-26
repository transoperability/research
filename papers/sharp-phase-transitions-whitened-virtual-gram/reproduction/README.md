# Sharp Phase Transitions, Whitened Virtual-Gram Transfer, and Singular-Phase Clark Compression for Multi-Mode Cauchy-Pick Kernels (1.0.0)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: 0009-0007-6512-3326
URLs: https://www.transoperability.com/ · https://www.transoperability.org/
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT

## Contents
- `INTAKE-W2-B01_1.0.0.pdf`: compiled 5-page paper (byte-identical to standalone release PDF).
- `main.tex`: complete LaTeX source (`pdflatex`, 3 passes, `[expansion=false]{microtype}`).
- Module 1: `SharpPairBlindObstructionPhaseDiagram.lean`, `verify_sharp_pair_blind_obstruction_phase_diagram.py`.
- Module 2: `WhitenedLocalizedVirtualGramTransfer.lean`, `verify_whitened_localized_virtual_gram_transfer.py`.
- Module 3: `SingularPhaseEvenOddClarkCompression.lean`, `verify_singular_phase_even_odd_clark_compression.py`.
- `RUN_RECORD.md`, `CITATION.cff`, `SHA256SUMS`.

## Quick Replay
```bash
python3 -I -B verify_sharp_pair_blind_obstruction_phase_diagram.py
python3 -I -B verify_whitened_localized_virtual_gram_transfer.py
python3 -I -B verify_singular_phase_even_odd_clark_compression.py
sha256sum -c SHA256SUMS
```

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25406452
