# Run Record

- **Manuscript:** `paper/main.tex` -> `paper/main.pdf` (3 pages, 3-pass `pdflatex`, 0 warnings, 0 overfull hboxes).
- **Verifier:** `evidence/verify.py` (AST 7-ZERO `(0, 0, 0, 0, 0, 0, 0)`, 0-byte diff between `python3 -I -B` and `python3 -I -B -O`).
- **Checks:**
  - Rank-3 binary canonical exhaustion: `126` pairs, `0` irreducible sextics.
  - Rank-4 binary canonical exhaustion: `9009` pairs (`30` polys), `0` irreducible sextics.
  - Rank-5 binary universal exhaustion: `169911` pairs (`101` polys), `6` irreducible (`S6=4, S3wrS2=1, S2wrS3=1`), `88` reducible with integer root, `7` explicit factorizations; `A6=0`, `PGL2_5=0`.
  - Quinary $\mathbb{F}_5^2$ $k=6$: `q6=(1, -36, 460, -2525, 5600, -3625, 625)`, `Gal=S_6`, bracket `(14750/1000, 14751/1000)`.
  - Quinary $\mathbb{F}_5^2$ $k=7$: `q7=(1, -49, 910, -8020, 34825, -72375, 62500, -15625)`, `Gal=S_7`, bracket `(15851/1000, 15852/1000)`.
  - Negative projection control: $\mathbb{F}_5^2 \to \mathbb{F}_5^1$ collapses $|A_{5,7}|=7 \to 4$, $|B_{5,7}|=7 \to 5$.

## Release build

- Released version: 1.0.0, https://doi.org/10.5281/zenodo.25321121
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
