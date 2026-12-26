# Unconditional uniqueness of the Jupiter period relation (315,344) in the Antikythera four-gear model

Author: Henry Chan Jung · Independent Researcher, Seoul, Republic of Korea (B2AGI · TRANSOPERABILITY), ORCID 0009-0007-6512-3326  
Websites: https://www.transoperability.com/ · https://www.transoperability.org/  
Keywords: Antikythera Mechanism, Jupiter, period relations, epicyclic gearing, Diophantine equations, B2AGI, Transoperability, Theory of Transoperability, ToT

- `paper/main.pdf` — the paper (Version 1.0.3, 16 pages).
- `paper/main.tex` — LaTeX source.
- `certificates/antikythera_jupiter_proof.md`
- `verification/AntikytheraC2_kernel.lean`
- `verification/AntikytheraJupiterUnique.lean`
- `verification/mapping_historia_antikythera.md`
- `verification/verify_historia_antikythera_v1.py` — bounded `< 5,000` verifier.
- `verification/verify_gear_product_uniqueness.py` — unconditional gear-product verifier (`356,224` tuples, `36,039` reduced ratios, exact cutoff intervals).
- `witnesses/antikythera_jupiter_witnesses.json`

## Replay

Run from this folder:

- `$HOME/.elan/bin/lean verification/AntikytheraJupiterUnique.lean`
- `$HOME/.elan/bin/lean verification/AntikytheraC2_kernel.lean`
- `python3 -I verification/verify_historia_antikythera_v1.py`
- `python3 -I -B verification/verify_gear_product_uniqueness.py`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25243046
