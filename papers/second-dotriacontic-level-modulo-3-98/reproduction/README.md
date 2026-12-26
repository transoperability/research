# Second Dotriacontic Level Modulo $3^{98}$

Exact 3-adic certification of the second dotriacontic level ($m = 32$) modulo
$M_Y = 3^{98} = 57264168970223481226273458862846808078011946889$ ($M_D = 3^{95}$).

## Author
Henry Chan Jung
B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — LaTeX source (v1.0.1)
- `paper/main.pdf` — compiled 5-page A4 PDF
- `paper/generate_fig.py` — figure generator
- `paper/fig1_dotriacontic_3p98.pdf` — four-panel vector figure
- `verification/verify_mod57264168970223481226273458862846808078011946889_dotriacontic.py` — standalone exact verifier (89 checks, `--mutate {1,2,3}`, `--negative`, invalid-arg exit `2`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_mod57264168970223481226273458862846808078011946889_dotriacontic.py
python3 -I -B -O verification/verify_mod57264168970223481226273458862846808078011946889_dotriacontic.py
python3 -I -B verification/verify_mod57264168970223481226273458862846808078011946889_dotriacontic.py --mutate 1
python3 -I -B verification/verify_mod57264168970223481226273458862846808078011946889_dotriacontic.py --mutate 2
python3 -I -B verification/verify_mod57264168970223481226273458862846808078011946889_dotriacontic.py --mutate 3
python3 -I -B verification/verify_mod57264168970223481226273458862846808078011946889_dotriacontic.py --negative
```

Concept DOI: https://doi.org/10.5281/zenodo.25542383 (prior v1.0.0 release: https://doi.org/10.5281/zenodo.25542384)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25612619
