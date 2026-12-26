# Changelog

## 1.0.1 — 2026-12-25

- Clarified evidence scope in title, abstract, Section 2, and Section 4: the complete hand proof of the integer lower bound in Theorem 1 is deferred to a companion note, while the LP upper bound, algebraic gap formula, and finite exact checks remain explicitly documented.
- Added an explicit two-line analytical proof in Proposition 1 that $\Gamma(c) \le 7/5$ for all $c > 0$ with equality uniquely at $c = 1/4$.
- Updated Table 1 small-instance rows ($D \le 4, s \le 3$) to `not computed here` / `---` and removed the unsupported small-instance claim from the abstract.
- Clarified that `C4_theorem2_chain_exact_nodes` checks chain inequalities across 49 sampled schedules (357 nodes) at $(D,s) \in \{(3,2),(4,2),(3,3)\}$, and clarified the `C7` 0.4777 diagnostic.
- Added the contrast noting that Hennebelle and Segev Lemmas 4.3–4.4 yield only $6/5$ at $c = 1/4$, added a brief instance-structure summary in Section 2, added the Levi–Roundy–Shmoys (2006) reference, and added journal volume/issue/pages `1(2):153–173` for Nonner and Souza (2009).
- Added CLI rejection of unknown flags (exit code 2) in both Python verifiers and documented companion verifier and negative-control commands in `README.md`.
- Updated author URLs (`www.b2agi.com`, `www.transoperability.com`, `www.transoperability.org`), Concept DOI (`10.5281/zenodo.25618261`), previous version DOI (`10.5281/zenodo.25618262`), cleaned topical PDF keywords, removed the blank author line, and standardized the `Use of AI tools.` lead-in.

## 1.0.0 — 2026-12-25

- Initial preprint release (`Status: Preprint (Version 1.0.0)`).
- Prior bounds separated Bieńkowski et al. (*SODA 2014*, 1.791), Bieńkowski et al. (*J. Scheduling* 2015, `arXiv:1212.3233`, 1.207/1.245/6/5), and Nonner & Souza (2009, 5/3).
