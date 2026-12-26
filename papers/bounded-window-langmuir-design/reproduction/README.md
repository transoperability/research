# Shot Noise, Bounded Windows, and Budget-Inversion Crossovers in Coalescing Multi-Site Langmuir Optimal Designs (1.0.0)

Exact rational source-check verification archive for the coalescing ($d \to 0^+$) $h$-site Langmuir optimal-design extensions under binomial shot noise and ($h=2$) symmetric bounded concentration windows.

## Contents
- `shot_noise_bounded_window_langmuir_1.0.0.tex`: LaTeX manuscript source.
- `shot_noise_bounded_window_langmuir_1.0.0.pdf`: Compiled PDF manuscript.
- `verification/verify_shot_noise_bounded_window.py`: Pure-Python (`fractions.Fraction`, `ast`) 10-gate finite certificate verifier.
- `figures/generate_fig1_bounded_window.py`: Figure 1 generator script.
- `figures/fig1_bounded_window.pdf` / `figures/fig1_bounded_window.png`: Figure 1 outputs.
- `SHA256SUMS`: SHA-256 digests of every other file in the archive.

## Verification
Run from the extracted archive root:
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify_shot_noise_bounded_window.py
python3 -I -B -O verification/verify_shot_noise_bounded_window.py
```
Both Python commands output `SUMMARY 10 10` and `ALL GATES PASSED: 10/10 (source checks passed)` with exit status `0`.

## Figure 1

The exact arithmetic checks above use the Python standard library. To redraw the illustration in a separate working copy, run python3 figures/generate_fig1_bounded_window.py from that copy's root. This writes the PDF and PNG in figures/. The supplied plot was produced with Matplotlib 3.10.1. The generator was also tested with Matplotlib 3.11.2 and NumPy 2.5.4. Rendering and metadata can vary by version. Verify the original archive before regenerating the figure.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25225499
