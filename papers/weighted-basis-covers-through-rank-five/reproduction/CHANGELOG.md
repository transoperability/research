# Changelog

## 1.0.1 — January 1, 2027
- Post-release review fixes above v1.0.0 (`10.5281/zenodo.25850804`):
  - Clarified prior-work attribution in `Key idea` (`Original question`): Huh–Michałek–Wang–Xiao Theorem 6.1 is stated for the uniform random basis of a representable matroid, with the weighted form following by parallel replication.
  - Expanded `Prior results` to credit Kangsu Kim's Lean repository for the singleton partition, the two-singletons-and-rest bound in every rank, and the equality test wherever the bound is available, and specified the exact incremental extensions of `Theorem~\ref{goal}`, the paving theorem, and `Theorem~\ref{blocktest}`.
  - Removed undefined "conditional rank-six cases (8, 11, 15, 25, 27, 29, 32 and 46)" wording from `Key idea`, `Open Questions`, and `Start here`, replacing it with the exact description of `checks/entry.csv` (85 orbit representatives, 22,500 labelled six-mark covers; completeness itself open).
  - Hardened `checks/check.py`, `checks/constants.py`, and `checks/direct.py`: added strict CLI parsing (`--negative` exits `1` on a flipped core assertion; unknown arguments exit `2`) and wrapped `entry.csv` loading in `checks/direct.py` in a `with` block to eliminate `ResourceWarning`.
  - Applied clarity edits: paving proof base note (`d=2,3` and `k=0`), nonzero-coefficient premise in the price lemma, explicit two-label inequality phrasing in triangle mark restoration, and bibliography year/title cleanup for `[H]`.
  - Release-candidate hygiene: removed page-1 own-DOI banner and top-level `CITATION.cff` `doi:`, updated `README.md` with `Prior public versions:` and strict `-W error` / `--negative` checks (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.0 — January 1, 2027
- Initial integrated release candidate combining the rank-at-most-five and arbitrary-rank paving-matroid proofs into a single standalone manuscript (separate from the published rank-four series).
- Removed `verify.sh` and replaced it with plain-text replay commands in `README.md`.
- Removed `__debug__` guards and replaced `assert` statements with explicit `RuntimeError` checks in `checks/check.py`, `checks/constants.py`, and `checks/direct.py` so `python3 -I -B -O` matches `checks/<name>.log` byte-for-byte.
- Changed `checks/direct.py` to open `entry.csv` relative to `Path(__file__).resolve().parent`.
- Applied house style: A4 layout, version line, `Keywords:` matching `pdfinfo` and `CITATION.cff`, `Use of AI tools.`, `Key idea` box, `Open Questions` (`Settled · Open · Decisive step · Start here`), and `Acknowledgments` thanking Kangsu Kim (noting independence of Kim's Lean repository).
