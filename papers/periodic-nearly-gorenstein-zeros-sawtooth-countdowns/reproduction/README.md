# Periodic Inverse-Canonical-Gap Zeros and Sawtooth Countdowns on the Left-Only Boundary (Version 1.0.3)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
ORCID: https://orcid.org/0009-0007-6512-3326  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
Status: Version `1.0.3` (post-release review revision, December 24, 2026)

## Summary
On the left-only boundary $w_R = 0$ ($S = \langle e, x - w_L, \dots, x \rangle$, $d = 2 + w_L m$, $x = p_L d + 2$, $e = x - d$), the anti-canonical-gap cardinality $\Delta_I(S) = |\operatorname{tr}(K(S)) \setminus I(S)| = \sum_r \lfloor (i_r - t_r)/e \rfloor$ (where $I(S) = (S : K(S))$ is distinguished explicitly from the conductor ideal $D(S) = (S : \mathbb{N}) = F(S) + 1 + \mathbb{N}$) vanishes periodically ($\operatorname{tr}(K(S)) = I(S)$, inverse-canonical-gap zeros) at $m_k = k(p_L + 1) - 1$ for $w_L = 1$ and $m_k = k p_L$ for $w_L = 2$ ($k = 1..4$, $p_L \in \{6,7,8,9\}$). The zeros with $k = 2$ and $k = 3$ are each preceded by a linear sawtooth countdown independent of $w_L$: $\Delta_I(S_{m_2 - j}) = 2j$ ($[6,4,2,0]$) and $\Delta_I(S_{m_3 - j}) = j(2p_L + 2)$ ($j = 0..3$). Immediately after $k = 2$ ($m = m_2 + 1$), both families jump to the identical Apéry-slice spike $|\mathcal{G}_{\mathrm{Ap}}(S)| = 2p_L - 4$, with full-difference peaks $2p_L(p_L - 2)$ ($w_L = 1$) and $4p_L^2 - 4p_L - 2$ ($w_L = 2$). Note that $\Delta_I(S) = 0$ does not imply the standard nearly Gorenstein condition $S \setminus \{0\} \subseteq \operatorname{tr}(K(S))$.

## Contents
- `paper/main.tex` — LaTeX source (`10pt,a4paper`, `lmodern`, `microtype`, `xcolor`, `hyperref`).
- `paper/main.pdf` — Compiled PDF (sole PDF in package).
- `paper/fig_oq97.png` — Two-panel figure (sawtooth trajectory + post-$k=2$ spike scaling).
- `verification/verify_self_w2_p01_oq97.py` — Pure-integer, division-free, modulo-free, float-free verifier (`sys` only, `need = -inf`).
- `CHANGELOG.md` — Revision history.
- `RUN_RECORD.txt` — Verification and post-release review revision summary.
- `SHA256SUMS` — SHA-256 digests of all package files.

## Reproduction
```bash
python3 -I -B verification/verify_self_w2_p01_oq97.py
python3 -I -B -O verification/verify_self_w2_p01_oq97.py
python3 -I -B verification/verify_self_w2_p01_oq97.py --negative
```

- Normal / `-O`: `104/104` PASS, exit code `0`, byte-identical stdout (`DUAL_MODE_DIFF=0`)
- `--negative`: `0/104`, `NEGATIVE_CONTROL: REJECTED_AS_EXPECTED`, exit code `1`

## Identifiers
- Concept DOI: https://doi.org/10.5281/zenodo.25469576
- Prior published version (1.0.2): https://doi.org/10.5281/zenodo.25553833
- Prior published version (1.0.1): https://doi.org/10.5281/zenodo.25516696
- Prior published version (1.0.0): https://doi.org/10.5281/zenodo.25469577

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25604747
