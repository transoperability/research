# Cut-Cone Rigidity on the Split-Graph Stratum of Coordinate Projection Volumes

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.5  
**DOI:** `doi:10.5281/zenodo.25649224`  
**Previous version:** `doi:10.5281/zenodo.25572390` (v1.0.4; concept: `doi:10.5281/zenodo.25467531`)  
**Date:** December 2026  
**License:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`)

## Overview

This bundle accompanies Version 1.0.5 of the paper *Cut-Cone Rigidity on the Split-Graph Stratum of Coordinate Projection Volumes* (`split_stratum_cut_cone_1.0.5.pdf`, 11 pages, A4) and its exact rational verification script.

The paper determines the exact realizability locus of $(n-2)$-dimensional coordinate projection volume matrices $P(K)$ whose support graph is a complete split graph $G(P) = K_s \vee \overline{K_z}$ ($s \ge 3$, $z \ge 2$, $n = s + z$). Positive diagonal congruence normalizes the mixed block to $\mathbf{1}_{s \times z}$ and determines the clique block $M$ up to a common positive scalar factor $t^2$ (unique upon fixing one clique entry such as $M_{12} = 1$). Our main results prove:
1. **Theorem 1 (Cut-Cone Rigidity):** $\widetilde{P}(M) \in \mathcal{R}_{s+z}$ if and only if $M \in \operatorname{CUT}_s^{\mathrm{full}}$, the full-rank subcone of the $s$-point cut cone; every $(n-2)$-dimensional Ptolemy realization reduces, after relabelling $S$, to a $1$-dimensional line metric whose nested cuts already span $\mathbf{1}_S^\perp$.
2. **Theorem 2 ($s=3$, all $z \ge 2$):** $\widetilde{P}(x, y, z_3) \in \overline{\mathcal{R}_{3+z}}$ (equivalently, $\widetilde{P}(x, y, z_3) \in \mathcal{L}_{3+z}^+$) iff the square-root triangle inequalities hold, whereas $\widetilde{P}(x, y, z_3) \in \mathcal{R}_{3+z}$ iff the linear triangle inequalities hold, realized explicitly by the weighted permutohedron-box $K(x, y, z_3)$.
3. **Corollary 3 (Lowest-Dimension Zero-Row-Free Witness at $n = 5$):** $\widetilde{P}(3, 1, 1) \in \overline{\mathcal{R}_{3+z}} \setminus \mathcal{R}_{3+z}$ for all $z \ge 2$ (in particular $n = 5$, with both $n = 3$ and $n = 4$ closed).
4. **Theorem 4 & Remark 7 (Rank-Deficient Cut-Cone Gap at $s = 4$ and Closure Distinction):** The $4$-cycle metric $M_{C_4}$ lies in $\operatorname{CUT}_4 \setminus \operatorname{CUT}_4^{\mathrm{full}}$, proving $\widetilde{P}(M_{C_4}) \in \overline{\mathcal{R}_{4+z}} \setminus \mathcal{R}_{4+z}$; Remark 7 distinguishes the relative closure within the normalized slice ($\operatorname{CUT}_s$) from the ambient realizability closure $\overline{\mathcal{R}_n}$.

## Changes from Version 1.0.4

Following post-release review of Version 1.0.4 (`doi:10.5281/zenodo.25572390`), Version 1.0.5:
- Unifies the checksum manifest filename to `SHA256SUMS.txt` across the reproduction archive, `README.md`, and `RUN_RECORD.md`, aligns the `README.md` archive filename and PDF byte size with the packaged files, and lists both official websites (`.com` and `.org`) on Page 1.
- Adds the explicit $n = 3$ base case ($\overline{\mathcal{R}_3} \setminus \mathcal{R}_3 = \emptyset$ via axis-aligned boxes) to the proof of Corollary 3 alongside $\mathcal{R}_4 = \mathcal{L}_4^+$.
- Cites the companion paper on the strictly positive flat stratum (`doi:10.5281/zenodo.25466974`) in Section 1 and the bibliography, and clarifies the specific roles of Huh (Conjecture 1.6) and Folkerts (rank-three obstructions on $K_n$) in Section 1.

## Contents

- `split_stratum_cut_cone_1.0.5.pdf` — Compiled manuscript (11 pages, A4, 498470 bytes, 0 warnings, 0 overfull boxes).
- `main.tex` — Complete LaTeX source.
- `scripts/verify_split_stratum_cut_cone.py` — Pure-`Fraction` exact rational verifier (zero floating-point literals, zero `float()` calls, zero `assert` statements, zero warnings; 4/4 negative-control traps across Checks 1–4).
- `RUN_RECORD.md` — Reproducible verification and PDF inspection log.
- `CITATION.cff` — Machine-readable citation metadata (CC-BY-4.0).
- `SHA256SUMS.txt` — SHA-256 checksums for all tracked bundle files (excluding itself).

## Reproducing the Exact Verification

```bash
unzip cut-cone-rigidity-split-graph-stratum-reproduction-1.0.5.zip
cd split_stratum_cut_cone_1.0.5
sha256sum -c SHA256SUMS.txt
python3 -I -S -B -W error scripts/verify_split_stratum_cut_cone.py
python3 -O -I -S -B -W error scripts/verify_split_stratum_cut_cone.py
python3 -I -S -B -W error scripts/verify_split_stratum_cut_cone.py --negative   # expected exit code 2
```

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25649224

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25649224
