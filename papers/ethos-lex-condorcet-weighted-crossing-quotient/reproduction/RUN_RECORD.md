# Run record — version 1.0.1, 19 December 2026

Fresh unpack of `ethos-lex-condorcet-weighted-crossing-quotient-1.0.1.zip` into an empty folder (`paper/main.pdf`, 13 pages, pdfTeX).

| Step | Result | Details / Last line |
| --- | --- | --- |
| `sha256sum -c SHA256SUMS` | PASS | 13/13 OK (single root `SHA256SUMS`, 0 unmanifested files) |
| `python3 -I -S -B verification/verify_nine_slack.py` | PASS | 0-diff vs `-I -S -B -O`; `NINE_SLACK_PASS ... n493_min=37` |
| `python3 -I -S -B verification/verify_nine.py` | PASS | 0-diff vs `-I -S -B -O`; `N=488 S8=1960 S7=3488 singleton_blocks=36 residual=0 lhs=4352 rhs=4880` |
| `python3 -I -S -B verification/weighted-quotient/verify_v14_weighted_quotient.py` | PASS | 0-diff vs `-I -S -B -O`; `OVERALL PASS : True` |
| `python3 -I -S -B verification/component-bounds/verify_v14_never_middle_components.py` | PASS | 0-diff vs `-I -S -B -O`; `OVERALL PASS : True` |
| `pdflatex main.tex` (3 passes) | PASS | 0 warnings, 0 overfulls, 13 pages |
| `verification/DeletionSlack.lean` | NOT RE-EXECUTED | Preserved verbatim from Version 1.0.0; Lean 4 not installed in this build environment |

## Release build

- Released version: 1.0.2, https://doi.org/10.5281/zenodo.25394375
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
