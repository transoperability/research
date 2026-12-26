# Dimensions of the varieties of algebras with a multiplicative or quasi-multiplicative basis

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, [www.transoperability.com](https://www.transoperability.com) · [www.transoperability.org](https://www.transoperability.org), [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326))  
**Date:** December 26, 2026  
**Version:** 1.0.1

## Contents

- `main.pdf` / `main.tex`: Manuscript giving an independent proof of Conjecture 3 of Kaygorodov, Khudoyberdiyev, and Yusupov (arXiv:2612.38449v1, submitted 23 December 2026; first proved in MBMath Issue #1, 24 December 2026) for every $n$ in all three classes (Theorem A), exact dimensions of the quasi-multiplicative locus (Theorem D), single-orbit degenerations $A_n^\varepsilon \to L_n^\varepsilon$ for $n \ge 3$ (Theorem B), a self-contained proof that $L_n^\varepsilon$ admits no QMB (Theorem C; case $\varepsilon = -1$ and $N_q(n) = n+1$ due to P. Bijwe, 24 December 2026), and Proposition E ($L_n$ among Lie algebras).
- `independent_check.py`: Verifier of record (Python standard library). Checks exact ranks modulo $2^{31}-1$ for Theorems A and D ($n \le 7$), all types for $n = 2, 3$, degenerations as identities in $t$ ($3 \le n \le 10$), and finite-field controls over $\mathbb{F}_3$ and $\mathbb{F}_5$ (controls only, not proofs over $\mathbb{C}$). Includes 1 built-in negative control ($\lambda=0$ rank $n^2$), exits 2 on unexpected CLI arguments, and exits 1 if claimed values are mutated.
- `verify_mb.py` and `verify_mb.c`: Cross-language secondary verification pair producing byte-identical output (`stream_hash=970f6611d004b5a5`).
- `MultBasis.lean`: Lean 4.35.0 formalisation (no Mathlib, no `sorry`). Over the integers, the linear systems have only the zero solution for all $n$ and all shifts, plus dimension identities; closures, degenerations, and Theorems B to E are not formalised.
- `CITATION.cff`: Citation metadata.
- `SHA256SUMS`: SHA-256 checksums of all files in this archive.

## Reproduction

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B -W error independent_check.py
python3 -I -S -B -W error -O independent_check.py
python3 -I -S -B -W error verify_mb.py
gcc -O2 -Wall -Wextra verify_mb.c -o verify_mb && ./verify_mb
```

## Prior work attribution

- I. Kaygorodov, A. Khudoyberdiyev, R. Yusupov, *Algebras with a multiplicative basis: 2-dimensional algebras, embeddings, and open questions*, [arXiv:2612.38449v1](https://arxiv.org/abs/2612.38449) [math.RA], submitted 23 December 2026.
- Authors of MBMath Issue #1 (24 December 2026): [khudoyberdiyevabror/MBMath#1](https://github.com/khudoyberdiyevabror/MBMath/issues/1) (first proof of Conjecture 3 for all $n$ across all three classes and non-closedness).
- P. Bijwe (24 December 2026):
  - [kaygorodov-conj2-nq-part1-proof](https://github.com/pranavbijwe/kaygorodov-conj2-nq-part1-proof) ($N_q(n) = n+1$)
  - [kaygorodov-conj9-degeneration-disproof](https://github.com/pranavbijwe/kaygorodov-conj9-degeneration-disproof) (Conjecture 9 false in both readings)

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Concept DOI (all versions): https://doi.org/10.5281/zenodo.25637223
Previous version (1.0.0): https://doi.org/10.5281/zenodo.25637224

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25641231
