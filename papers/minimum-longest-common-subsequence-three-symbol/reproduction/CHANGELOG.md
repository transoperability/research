# Changelog

## 1.0.2 (2026-12-22)

Corrected following post-release review pre-flight check:

- **Bibliography (`paper.tex`)**: Fixed the `wang2026deletion` entry (`arXiv:2609.16837`) to the exact author names and title: X. Wang, H. Li, and F.-W. Fu, *On Sequence Reconstruction Problem for $q$-ary Deletion Channels*. Refined the prose sentence in Section 1 crediting this work accordingly.
- **Bibliography (`paper.tex`)**: Added `doi:10.1145/1516512.1516519` to the `lueker2009` reference.
- **Abstract (`paper.tex`)**: Replaced ordinal phrasing ("First, ... Second, ... Third, ...") with `(i) ... (ii) ... (iii) ...`.
- **Metadata**: Updated version and date header to `1.0.2` (`2026-12-22`) in `paper.tex` and `CITATION.cff`, and refreshed `SHA256SUMS`. All theorems, proofs, tables, and verifier scripts are unchanged from `1.0.1-rc1`.

## 1.0.1-rc1 (2026-12-22)
- Fixed algebraic typo in Theorem 4.1, Step 2 (post-release review): corrected $3(p-1)-q$ with $p=a-9, q=b-9$ from $3a-b-30$ to $3a-b-21 = 2a-(b-a)-21 \ge 2a-22 > 0$ for all $a \ge 15$ ($b-a \le 1$), removing the unnecessary separate $a=15$ case.
- Updated `CITATION.cff` version to `1.0.1-rc1` and release date to `2026-12-22`.
- All theorems, bounds, tables, witnesses, and verifier scripts remain unchanged.
