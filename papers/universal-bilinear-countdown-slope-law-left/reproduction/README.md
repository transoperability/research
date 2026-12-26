# The Certified Bilinear Countdown Slope Law (k <= 6) on the Left-Only Boundary w_R = 0 (Version 1.0.5)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.5 (post-release review revision; prior v1.0.4 DOI: https://doi.org/10.5281/zenodo.25616941)
Date: December 25, 2026

## Summary
For $S = \langle e, x - w_L, \dots, x \rangle$ ($d = 2 + w_L m$, $x = p_L d + 2$, $e = x - d$), the anti-canonical-gap cardinality $\Delta_I(S) = |\operatorname{tr}(K(S)) \setminus I(S)| = \sum_r \lfloor (i_r - t_r)/e \rfloor$ (where $I(S) = (S : K(S))$ is distinguished explicitly from the conductor ideal $D(S) = (S : \mathbb{N}) = F(S) + 1 + \mathbb{N}$) satisfies $\Delta_I(S_{m_k - j}) = j \cdot \sigma(k, p_L)$ with $\sigma(k, p_L) = 2(k - 2)p_L + 2$ across all 178 certified checks ($w_L \in \{1, 2, 3, 4\}$). A proof for general $k$ remains open. The $j = 0$ zeros certify $\operatorname{tr}(K(S)) = I(S)$ (inverse-canonical-gap zeros), not by themselves nearly Gorenstein status $S \setminus \{0\} \subseteq \operatorname{tr}(K(S))$.

## Contents
- `paper/main.pdf` — Compiled 3-page A4 manuscript
- `paper/main.tex` — LaTeX source
- `paper/fig_oq98.png` — Figure 1 (regenerated from exact integer data; Panel (a) scoped to `k <= 6`, Panel (b) uses `\Delta_I(S_{m_k - j})` and open markers for uncertified `j = 3` points)
- `verification/generate_fig_oq98.py` — Script that regenerates `paper/fig_oq98.png` from exact integer data
- `verification/verify_self_w2_p01_oq98.py` — Standalone pure-integer verifier (`sys` only, zero float, zero div/mod, zero assert, `need = -inf`, strict CLI arg validation)
- `RUN_RECORD.txt` — Verification and post-release review revision summary
- `CHANGELOG.md` — Revision history
- `SHA256SUMS` — SHA-256 digests of all package files

## Verification
Run from the package root:

```bash
python3 -I -S -B -W error verification/verify_self_w2_p01_oq98.py
python3 -I -S -B -O -W error verification/verify_self_w2_p01_oq98.py
python3 -I -S -B verification/verify_self_w2_p01_oq98.py --negative
```

- Normal / `-O`: `178/178 PASS` (exit code `0`, byte-identical stdout across both modes, empty stderr)
  - `G1_wL1_k2_to_k6_countdown`: `80/80`
  - `G2_wL2_k2_to_k6_countdown`: `80/80`
  - `G3_wL3_k4_zero_and_slope`: `9/9`
  - `G4_wL4_k3_zero_and_slope`: `9/9`
- Negative control (`--negative`): `0/178` passing checks, `NEGATIVE_CONTROL: REJECTED_AS_EXPECTED` (exit code `1`)
- Unknown CLI flag (e.g., `--bogus`): exits `2` with `usage: verify_self_w2_p01_oq98.py [--negative]` on stderr

Prior published records:
- Concept DOI: https://doi.org/10.5281/zenodo.25469702
- Version 1.0.3: https://doi.org/10.5281/zenodo.25604811
- Version 1.0.2: https://doi.org/10.5281/zenodo.25553913
- Version 1.0.1: https://doi.org/10.5281/zenodo.25516893

Prior version 1.0.4: https://doi.org/10.5281/zenodo.25616941

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25632570
