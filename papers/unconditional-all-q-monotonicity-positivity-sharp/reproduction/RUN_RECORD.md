# Run record — version 1.0.4, December 26, 2026

| Step | Result | Evidence |
| --- | --- | --- |
| `python3 -I -B verification/verify_renyi2_monotonicity.py` | PASS | Dual-mode (`-I -B` and `-I -B -O`) byte-identical, `INTERNAL_SHA256=85c602a4bbe6a683f9d356b62552054bee229c74c6d3b8750c21fb47bd79110f` |
| `python3 -I -B verification/verify_renyi2_independent_audit.py` | PASS | Dual-mode byte-identical, `PASSED: 6/6`, `VERDICT: PASS`, `INTERNAL_SHA256: 8f99eaf9cb28dd3003c5095615ee5372d6b5ea3e42628ceb83ee7c8b6829b919` |
| Audit CLI guards (`--negative`, `--mutate 5`, `--bogus`) | PASS | `--negative` exit 1; `--mutate 5` exit 2; `--bogus` exit 2 |
| `python3 -I -B verification/einsum_crosscheck.py` | PASS | `q=3` direct replica contraction labeled `random+degenerate states`; Bell gap `0.6931471805599453 == log 2` |
| `lean/Renyi2MultiEntropy.lean` | NOT RE-RUN | Lean 4 CLI not installed in sandbox; provided as source for independent compilation |
| `pdflatex` (3 passes) | PASS | 7 pages A4, 403,892 bytes, 0 errors, 0 warnings, 0 overfull hboxes, max `xMax=535.05 pt` |

## Revision notes

- Version 1.0.4 is a post-release review revision of v1.0.3 (`https://doi.org/10.5281/zenodo.25627056`), under concept DOI `https://doi.org/10.5281/zenodo.25550811`.
- Added explicit block-merging reduction and 1-block endpoint sentence ($S_2^{(1)}=0\le S_2^{(2)}$) in Theorem 2 proof (`paper.tex`).
- Added strict unknown-argument and `--mutate` range rejection (`exit 2`) to `verification/verify_renyi2_independent_audit.py`.
- Clarified `verification/einsum_crosscheck.py` output label to `over random+degenerate states:`.
- Repeated `(unnormalized integer amplitudes)` next to $G = 191{,}236{,}992$ in Section 4; added $n=1$ von Neumann limit note in Introduction.
- Softened `lean/Renyi2MultiEntropy.lean` header claim (`Intended zero ...; no axiom output bundled`).
- Updated page 1 author block to include both `www.transoperability.com` and `www.transoperability.org`, added `pdfauthor={Henry Chan Jung}`, and stripped org/brand terms from `pdfkeywords`.

## Release build

- Released version: 1.0.4, https://doi.org/10.5281/zenodo.25639997
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
