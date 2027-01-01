# Run Record

- **Date:** 2027-01-01
- **Version:** `1.0.2` (candidate revision of `10.5281/zenodo.25421757`, concept `10.5281/zenodo.25315507`)
- **Python:** `python3 -I -B` vs `python3 -I -B -O` (exit `0` both modes, `0`-byte diff, stdout `8,005` bytes, SHA-256 `6e3f243c954d7c1383005c78a18d29fa5312a8e1142547abf78669300c011dfb`)
- **AST Gate:** `asserts=0, floats=0, divs=0, bad_calls=0`
- **Mutation check (temporary copy):** changing `(5, 2310, 6911)` to `(5, 2310, 6913)` raises `RuntimeError: VERIFICATION_FAILED: q_5=6913 invalid` (exit `1`).
- **LaTeX:** 3-pass `pdflatex` (`paper/main.pdf`, 4 pages, US Letter `612 x 792 pts`, `96,230` bytes, 0 errors, 0 warnings, 0 overfulls, 0 underfulls)
- **Sub-greedy exact reduction:** 0 mismatches across all $x \in [1, qm-1]$ for all 11 coprime sub-greedy prime powers of $m=30$ (including $q=49=7^2$) and all 10 coprime sub-greedy prime powers of $m=42$.
- **Carry-over sufficiency:** verified at $m \in \{6, 30, 210\}$ (`B = 2*sigma*(m)+1 = 3*1 + 2*(sigma*(m)-1)`, threshold ceiling `3`).
- **Primorial separation:** $k=2,\dots,7$ verified (`k=5` $n=15964410$, $f_1^*=36$, $f_\infty^* \le 12$; `k=6` $n=2905973070$, $f_1^*=70$, $f_\infty^* \le 15$; `k=7` $n=889211933610$, $f_1^*=131$, $f_\infty^* \le 17$, gap $\ge 114$).

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25861402
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Final deposited PDF

The PDF described above is the reviewed candidate. The deposited file paper/main.pdf was typeset again with its DOI: 96230 bytes, SHA-256 4b2e169617b002d327d1b2b6d741af1d31cc6c5d3a506ac2cd6fafdc566853a5. SHA256SUMS lists the deposited bytes.
