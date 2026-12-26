# Verification Run Record (Version 1.0.2)

- **Python Verifier:** `verification/verify_shavit_conjecture13.py` (unchanged from Version 1.0.1)
- **Verifier SHA-256:** `356600c86a67135c09fb03668ede1332946cbac3e4e9bea0dea63998c6de4d91`
- **Lean 4 Companion:** `verification/ShavitConjecture13.lean` (unchanged from Version 1.0.1, SHA-256 `aca24f452e321d8e9a19d4a2e6bc310a8506c4d05c50d4bc301039c62370d9a3`)
- **AST Pure-Computation Check:** `imports = ['ast', 'fractions', 'sys']`, zero `assert`, zero `float`, zero prohibited dynamic/OS calls.

## Executed Commands & Outcomes

1. `python3 -I -S -B -W error verification/verify_shavit_conjecture13.py` — `SHAVIT_CONJ13_VERIFIER_PASS weights=197 sym=142 pairs=339 sep=142 mod=6176 brackets=7(0.3819660112..0.4980912151)` (exit `0`)
2. `python3 -O -I -S -B -W error verification/verify_shavit_conjecture13.py` — byte-identical to standard mode (`diff -u` empty, exit `0`)
3. `python3 -I -S -B -W error verification/verify_shavit_conjecture13.py --negative` — `NEGATIVE_REJECTED: P_1((3-sqrt(5))/2) = 0 in Z[(1+sqrt(5))/2], forcing R_C(1/2) = R_B(1/2) = 1/2` (exit `2`)
4. Exact rational verification of $m = 8$ Bolzano bracket: $P_8(499036/10^6) < 0 < P_8(499037/10^6)$ and exact $V_1(t_1^\ast) = 1 + \sqrt{5}/2$ in $\mathbb{Q}(\sqrt{5})$ verified in Python `fractions.Fraction`.

## LaTeX Build Record

- **Source:** `paper/main.tex`
- **Output:** `paper/shavit-conjecture13-strict-half-1.0.2.pdf` (release PDF: `Jung_2026_shavit-conjecture13-strict-half.pdf`)
- **Build:** 3-pass `pdflatex -interaction=nonstopmode`, 8 pages (A4), 459,728 bytes, 0 warnings, 0 overfull/underfull hboxes.
- **PDF SHA-256:** `370014267bf66c2904a87346b219fd247509a64b431579a325636f8956d9d27b`

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25649158
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
