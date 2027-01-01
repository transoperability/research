# Changelog


## Version 1.0.0 (January 2, 2027, revision 3)
- Applied corrections from post-release review:
  - Theorem 3(2) and its proof: removed the unproved claim $(1-q^2)T(1,k)\succeq 0$ for even $k\ge 2$, listed it as open statement (C) alongside (A) and (B), and gave the direct nonnegative formula $(1-q^2)T(1,0)=q^2(1+q+q^2+2q^3+q^6)(-q^5;q^2)_\infty/(1-q^4)$ plus exact $1-q^2$ cancellation proofs for $r\ge 2, k=0$ and $k=1$.
  - Section 7 Open Questions: added (C) to Open item (1) and Decisive step.
  - Theorem 1, last sentence: clarified that $(q^4;q^4)_\infty F_{-1,-1,1}(q^2)$ is strictly positive at every even degree (and vanishes at odd degrees).
  - Notation fix: replaced $(-q^{k+1};-q)_{m+1}$ with $((-q)^{k+1};-q)_{m+1}$ in both occurrences in the proof of Theorem 2.

## Version 1.0.0 (January 2, 2027, revision 2)
- Applied corrections from post-release review:
  - Corrected the worked example for $F_{-1,-1,-1}(q)$ in Section 1 to $1 + q + q^2 - q^3 + q^4 - 4q^5 + 3q^6 - 9q^7 + \cdots$ ($a(3)=-1, a(4)=+1, a(5)=-4, a(6)=+3$).
  - Revised Theorem 3(2) and its proof to state partial positivity results and separate open statements (A) and (B), removing the false residual condition $(1-q^2)\sum_{k\ge 2}T(r,k)\succeq 0$ (whose $r=2$ term has $[q^{23}]=-1$).
  - Updated the abstract and Open Questions to match the revised Theorem 3(2) and remove raw source-paper LaTeX labels in favor of Conjectures 3.2, 3.3, and 3.6 of Andrews and El Bachraoui (2026).
  - Replaced broad wording ("settled") with exact theorem scope in the abstract, introduction, Theorem 1, and Open Questions.
  - Added DOIs for Fine (1988) and Gasper--Rahman (2004).

## Version 1.0.0 (January 1, 2027, initial build)
- Initial LaTeX manuscript, compiled A4 PDF, and pure-integer degree-60 verification script for Conjectures 3.2, 3.3, and 3.6 of Andrews and El Bachraoui (`arXiv:2612.50658v1`).

## Version 1.0.1 — January 2, 2027
- **CRITICAL proof fix (Theorem 4, Part 3)**: Corrected the Heine first transformation parameters for $E_{p1}$ (and $W_{p1}$) from $a=q, b\to 0$ to $a=q^2, b=q, c=-q^2$ (with $z=q^{2k+2}$ for $E_{p1}$ and $z=q^{2k+1}$ for $W_{p1}$), and stated ${}_2\phi_1(q^2, b; -q^2; q^2, z)$ with $b\to 0$ for $E_{p2}, W_{p2}$, with the explicit prefactor/Lambert derivation.
- **Proof clarity (Theorem 4, Parts 1–2)**: Explicitly defined $E_{p1}, E_{p2}, W_{p1}, W_{p2}$ and noted the $m \leftrightarrow n$ index swap used for $W_{-1,-1,1}$.
- **Verifier CLI hygiene**: Added strict validation in `verification/verify_tripod_qseries.py` so `--negative` accepts only `1|2|3|4`; invalid values (e.g. `--negative 0`, `--negative 5`, `--negative x`) print usage to stderr and exit with code `2`.
- **Proof polish**: Expanded the even-$k=2s$ ratio cancellation in the $T(r,k)\succeq 0$ claim; noted that the auxiliary $+q$ term affects only $[q^1]$, $Q_{\mathrm{rem}}(6)=1$ since $Q_{\mathrm{dom}}(6)=2$, $\mathrm{fac}_3 \succ 0$ justification, and the exact $q^3$ remainder coefficient `2`; updated `"zero division operators"` to `"zero true-division"` and clarified `CHECK2` scope in Table 1 caption.
- **Metadata & formatting**: Updated `CITATION.cff` (`version: "1.0.1"`, `date-released: "2027-01-02"`, Concept DOI `10.5281/zenodo.25872163`), page-1 Concept DOI / previous version (1.0.0) line using plain hyperlink text, and replaced `"collapse"`/`"collapses"` with `"reduce"`/`"reduces"`.
