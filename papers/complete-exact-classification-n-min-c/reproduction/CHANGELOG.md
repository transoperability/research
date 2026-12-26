# Changelog

## 1.0.1 (2026-12-21)
Changes following post-release review of version 1.0.0 (`doi:10.5281/zenodo.25445407`):

- **Theorem 3 proof, part (1):** Corrected the integer range for $c^2 - 41c + 294 < 0$ from $9 \le c \le 31$ to $10 \le c \le 31$, noting that at $c = 9$ it fails ($42 \cdot 2 = 84 < 90 = 9 \cdot 10$). Theorem 3 and all witnesses ($20 \le c \le 31$) are unaffected.
- **Theorems 2 and 3(2) proofs:** Explicitly closed the degenerate case $A$ independent with $A_{\mathrm{high}} = \emptyset$ (since $n \le 10 < c$ implies $A_{\mathrm{mid}} = \emptyset$ and $R(a) \to 0$, contradicting $R(3) < R(4) < \cdots$).
- **Open Question 1:** Replaced the approximate threshold wording ("$c = 45$ or $46$") with the exact $m = 8$ quadratic window $10 \le c \le 45$.
- **Abstract:** Refined the summary sentence to state $n_{\min}(c) \ge 11$ for all $c \ge 32$ and the general star-tree window law.
- **Verification script:** Added exact endpoint checks for the $m = 7$ ($10 \le c \le 31$) and $m = 8$ ($10 \le c \le 45$) quadratic windows in `verify_h114.py` (now 1,116 checks).
- **Metadata:** Updated version to `1.0.1`, added `type: article` and omitted `date-released` in `CITATION.cff`, and removed the internal prefix label before Concept DOI in `README.md`.

## 1.0.0 (2026-12-20)
Initial release (`doi:10.5281/zenodo.25445407`).
