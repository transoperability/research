# The sharp two-in-twenty-one supplement for three-agent matching on odd cliques

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326  
Homepages: https://www.transoperability.com/ · https://www.transoperability.org/  
Zenodo concept record: https://doi.org/10.5281/zenodo.25068734  
Prior Zenodo records: v1.0.2 (https://doi.org/10.5281/zenodo.25163271), v1.0.1 (https://doi.org/10.5281/zenodo.25078998)

- `paper/main.pdf` — the paper (v1.0.3).
- `paper/main.tex` — LaTeX source.
- `verification/verify.py` — exact pure-Python verification script.

## Reproduction

From the unpacked archive root:

```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25168355
