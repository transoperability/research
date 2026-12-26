# Second Enneacosic Level Modulo 3^89 (M_D = 3^86)

Exact 3-adic Hensel power series progression at M_Y = 3^89 = 2909321189362570808630465826492242446680483 and M_D = 3^86 = 107752636643058178097424660240453423951129.

## Author
Henry Chan Jung  
B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326  
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex`, `paper/main.pdf`: 3-page A4 manuscript
- `paper/fig1_enneacosic_3p89.pdf`: 2-panel vector figure
- `paper/generate_fig.py`: figure generator
- `verification/verify_mod2909321189362570808630465826492242446680483_enneacosic.py`: read-only pure-stdlib exact integer verifier (80/80 checks)
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Verification
```bash
python3 -I -B verification/verify_mod2909321189362570808630465826492242446680483_enneacosic.py
python3 -I -B -O verification/verify_mod2909321189362570808630465826492242446680483_enneacosic.py
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25493390
