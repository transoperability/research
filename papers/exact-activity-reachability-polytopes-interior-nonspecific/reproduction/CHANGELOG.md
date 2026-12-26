# Changelog

## 1.0.2 (2026-12-25)
- Renamed the negative-control CLI flag and status token in the manuscript, documentation, and verifier from internal shorthand to `--negative-check` (`NEGATIVE_CHECK detected=4/4`).
- Added Crossref DOIs for Hopfield (1974) (`10.1073/pnas.71.10.4135`) and Ninio (1975) (`10.1016/s0300-9084(75)80139-8`).

## 1.0.1 (2026-12-25)
- **CRITICAL attribution fix (MF1):** Added `Ninio1975` (*Biochimie* **57**(5), 587–595) to the bibliography and updated Section 1 and Remark attribution to credit Hopfield (1974) and Ninio (1975) independently.
- **Theorem 3 proof completion (MF2):** Replaced `"exact nonnegative linear combination"` with signed sum modulo invariants, added explicit cut interval definition $L(S, p) \le b(S) \le U(S, p)$, and added the sufficiency proof constructing $(m_i^+, m_i^-)$ inside the rate box.
- **Theorem 1 nondegeneracy & denominator (MF3):** Added nondegeneracy hypothesis $u_{i,\min} < u_{i,\max}$ and proved $p_{2i-1}/p_0 > 0$ so $Z(u_1, u_2) > 1 > 0$.
- **Boundary limits & unimodality (MF4):** Marked $c \to 0^+$ as a boundary limit outside the positive box in Table 1 and Theorem 2, noted $m^- \to \infty$ as $\gamma \to 0^+$ in Theorem 4, and added the derivative sign-change justification for unimodality in Theorem 2.
- **Verifier hardening & packaging (MF5):** Added strict CLI validation (exit `2` on unknown flags) and `--negative-check` (`NEGATIVE_CHECK detected=4/4`, exit `0`); added `README.md`, `CHANGELOG.md`, `CITATION.cff`; removed non-topical keywords; added `www.transoperability.org` alongside `.com` on Page 1; updated date to `Version 1.0.1, December 25, 2026`; deleted stale baseline remark phrase.
- **Recommended R1–R3:** Clarified boundary vs. Harunari et al. (2026) and Ravi (2026); removed `"biochemically realistic"` from Abstract; added $(m_1^+, m_1^-, m_2^+, m_2^-)$ and $(m^+, m^-)$ labels in Table 1; added the factored $d\ln g/dy$ proof in Theorem 4.

## 1.0.0 (2026-12-13)
- Initial Zenodo baseline release (`10.5281/zenodo.25607080`).
