# Cross-Closure Digraph Acyclicity and the Exact 1/8 Asymptotic Constant for Tri-Level Numerical Semigroups

- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Version**: 1.0.2 (December 2026)
- **Previous version**: `10.5281/zenodo.25551018` (v1.0.1; concept `10.5281/zenodo.25526547`)
- **License**: CC-BY-4.0

## Summary

For a numerical semigroup $S \neq \mathbb{N}$ of multiplicity $m_0 = \min(S \setminus \{0\})$, embedding dimension $e(S)$, type $t(S)$, and symmetry drop $d_{m_0}(S) = m_0 - \max_{C \in \mathbb{Z}} N_{m_0}(C)$, we prove that the exact asymptotic constant for tri-level (all-$k$ invariant, $d_{2m_0}(S) = d_{m_0}(S)$) numerical semigroups is

$$\lim_{d \to \infty} \frac{T_{\max}^{\mathrm{tri}}(d)}{d^2} = \frac{1}{8}.$$

The proof rests on the doubled-reference equivalence (Proposition 2.2), an exact integer cross-closure identity (Theorem 2.3) valid for every lower-tri-level semigroup ($U_{\ge 2}^-(C_0^*) = \emptyset$), which induces a strictly value-decreasing directed acyclic graph $D$ on the non-inert defect set $W_1$ with monotone absorption ($Y_v \subseteq Y_w$). Sink-weighted double counting proves $|Y| \le (h(h+1) - s_2(h-2))/2 + \varepsilon'$ (Theorem 3.3), establishes the universal non-asymptotic ceiling $t(S) - e(S) \le \binom{\lfloor d/2 \rfloor}{2} + d$ (Theorem 3.5), forces equality $|Y| = \binom{h+1}{2} + \varepsilon'$ for every $h \ge 3$ to satisfy $S_2 \subseteq \{c/2\}$, $|S_1| = h$, and $S_1$ a Sidon set with $S_1 + S_1 \subseteq Y$ (in particular $S_2 = \emptyset$ when $\varepsilon' = 0$), constructs an explicit height-4 $S_2 \neq \emptyset$ witness family at the exact threshold $h = 2$ (Theorem 4.1), and pairs Theorem 3.5 with self-contained height-3 shifted sum-free Sidon families (Theorem 4.2) for both parities of $d$.

## Changes from Version 1.0.1

Post-release review update relative to Version 1.0.1 (`doi:10.5281/zenodo.25551018`):
- Replaced the invalid $|U_0| > m_0/2$ inference and false uniqueness claim in Theorems 4.1 and 4.2 with complete all-$m_0$ and all-$h$ optimal-center pair-count proofs (identifying $6m_0 + 1$ in Theorem 4.1 and $5m_0$ in the odd case of Theorem 4.2), backed by direct verification for $20 \le m_0 \le 61$ in `verify_trilevel18.py`.
- Supplied the full proof of $d_{2m_0}(S) = \min_C \sum_w \min(|u_w(C)|, 2)$ and its equivalence with tri-level optimal centers (Proposition 2.2).
- Completed the Kunz overshoot check, reducible-element enumeration, and all-residue maximality proof in Theorem 4.1, and added the explicit greedy construction of $A_h$ and full $W_1 + W_1$ / height-overshoot classification in Theorem 4.2.
- Clarified the finite verification scope in Abstract and Section 5, scoped the symmetry-drop / tri-level definitions to our companion series, and corrected the DOI of `Jung2026NonMinGen` to concept `10.5281/zenodo.25474179` (v1.0.3 `10.5281/zenodo.25554357`).
- Added one-line justifications in Sections 2–4, listed the DAG edges in Figure 1(a) caption, added concept DOI to `CITATION.cff`, and standardized `SHA256SUMS.txt`.

## Archive Contents

- `trilevel18_1.0.2.pdf` — Compiled 14-page manuscript (A4, 532,149 bytes, 0 warnings/overfull boxes).
- `main.tex` — Complete LaTeX source.
- `fig_trilevel18.pdf` — Vector figure (Cross-closure DAG and exact $1/8$ asymptotic sandwich).
- `verify_trilevel18.py` — Standalone pure-integer and `fractions.Fraction` verifier (zero floats, zero `assert`, Python 3.9+ standard library only).
- `CITATION.cff` — Machine-readable citation metadata (with concept DOI).
- `CHANGELOG.md` — Summary of changes across versions.
- `RUN_RECORD.md` — Build, PDF metadata, and verification transcript summary.
- `SHA256SUMS.txt` — SHA-256 checksums for all archive files.

## Verification Instructions

```bash
python3 -I -S -B -W error verify_trilevel18.py
python3 -I -S -B -O -W error verify_trilevel18.py
python3 -I -S -B -W error verify_trilevel18.py --full
python3 -I -S -B -W error verify_trilevel18.py --negative   # exits with status 2
sha256sum -c SHA256SUMS.txt
```

Previous version archive: https://doi.org/10.5281/zenodo.25551018 (concept: https://doi.org/10.5281/zenodo.25526547)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25648797
