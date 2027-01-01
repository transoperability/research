# Even-degree Douglas-Rachford adaptation: an orthogonal blend identity and a lower bound at degree four

Author: Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
Website: https://www.transoperability.com
Version: 1.0.0 (January 1, 2027)
Keywords: Douglas-Rachford splitting, projection oracles, spectral moments, Chebyshev polynomials, Bernstein-Szego polynomials, minimax optimality, B2AGI, Transoperability, Theory of Transoperability, ToT
License: CC-BY-4.0

## Contents (flat root)
- `paper/main.pdf` — manuscript (A4, 6 pages, 108418 bytes, SHA-256 `839983e186c3b5ee0c041ed8a517352005c841ec5c9858d838e0c4fad4ddcd76`)
- `paper/main.tex` — LaTeX source (SHA-256 `ce0e27c05a1f4139641c43eb4e36ccc6b9eccd62e1cff3e12d5b4d1c3aa7550d`)
- `verify_dr_even_degree.py` — standalone pure-integer verifier (stdlib `sys` only, SHA-256 `37ded6f977d113e9cf77e343ec84174832900a6628b8f340b009829d690d322e`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Replay
Run from the unpacked top directory:
- `sha256sum -c SHA256SUMS`
- `python3 -I -S -B -W error verify_dr_even_degree.py`
- `python3 -I -S -B -O -W error verify_dr_even_degree.py`
- Negative controls: `--negative 1` .. `--negative 4` (each exits 1)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25863995
