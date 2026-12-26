# The All-Redundancy Coset-Floor Phase Transition for Binary Covering Codes of Radius 3 (Version 1.0.1)

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)  
**ORCID:** https://orcid.org/0009-0007-6512-3326  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.1  
**DOI:** `10.5281/zenodo.25490569` (Previous version: `10.5281/zenodo.25397278`)  
**License:** CC-BY-4.0

## Summary of Version 1.0.1 Changes (Post-Release Review)

- Replaced the invalid radius-2 Hamming ball argument in regime 1 of the proof of Theorem 1.1 with exact exhaustive verification over distinct-column rank-$r$ parity-check matrices for $r \in \{1, 2, 3, 4, 5\}$ ($n_0(4) = 5 \le 10$, $n_0(5) = 10 \le 11$).
- Restricted Theorem 1.1(1) to $r \in \{1,\dots,5\} \cup \{13, 14, \dots\}$ and Theorem 1.1(2) to $r \ge 1, r \ne 6$, and added Remark 1.4 certifying $r = 6$ as an explicit counterexample-backed exception ($n_0(6) \ge 17 > 13 = k_6 + 9$).
- Clarified the definition of $n_0(r)$ in Section 1 (distinct nonzero columns of $\mathbb{F}_2^r$ of rank $r$, $t \le 2^r - 1$) and clarified Control 3 in Section 4.1 as a sieve threshold at $r = 11, n = 34$.
- Updated `verify_all_redundancy_phase_transition.py` (149 pure-integer checks, byte-identical under `-I -S -B` and `-O -I -S -B`, plus `--negative` mode) and Figure 1(a).

## Build Record (Deposited PDF)

- **Filename:** `all-redundancy-coset-floor-phase-transition_1.0.1.pdf`
- **Tool:** `pdflatex` (3 passes, 0 warnings, 0 overfull/underfull boxes)
- **Producer:** `pdfTeX-1.40.24`
- **CreationDate:** `Mon Dec 21 12:45:26 2026 UTC`
- **Pages:** `6`
- **Bytes:** `573622`
- **SHA-256:** `4cc7e888338c46ee7b536f5848cdc4e1486bb440ff0f4407d65e1800230a7d67`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25490569
