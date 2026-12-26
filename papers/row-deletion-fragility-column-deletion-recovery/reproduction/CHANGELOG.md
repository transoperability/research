# Changelog

## 1.0.2 — 2026-12-25
- Added original-author citations for the Roux doubling construction and strength-three covering arrays: Colbourn, Martirosyan, van Trung, and Walker II (*Designs, Codes and Cryptography* 41, 2006, 33–57, citing G. Roux's 1987 Ph.D. dissertation), Sloane (*J. Combin. Des.* 1, 1993, 51–63), Chateauneuf and Kreher (*J. Combin. Des.* 10, 2002, 217–238), and Torres-Jimenez and Rodriguez-Tello (*Information Sciences* 185, 2012, 137–152).
- Added citation to the companion *Roux Twin-Pair Decomposition and Exact Column-Maximality* record (Concept DOI `10.5281/zenodo.25301317`, v1.0.3 `10.5281/zenodo.25601892`) in Sections 1 and 2, and qualified "classical" in the Abstract to apply strictly to the Roux construction.
- Corrected the bibliography title of `zen24980947` to *Thirty-row binary covering arrays of strength three with 65 and 66 columns*, merged the duplicate `zen24729153`/`zen24980947` entries, and added Concept DOI `10.5281/zenodo.25313491`, previous version DOIs (`v1.0.1` `10.5281/zenodo.25548813`, `v1.0.0` `10.5281/zenodo.25313492`), and both `transoperability.com` and `transoperability.org` URLs on page 1.
- Upgraded `verification/verify.py` (81 → 86 exact integer checks, 0 failures): added explicit structure and strength premise checks (upper-block twin equality, lower-block bitwise complement, nested $29 \times 64$ blocks in $A_{65}$ and $A_{66}$, $M_{21}$ strength-3, and $M_2$ strength-2), derived `row29_delta` directly from coverage checks, implemented real `file_writes` counting in the AST audit, and added a strict CLI `--negative` mode (flips $A_{29}[21][0]$ and exits 1 with 21 failures detected; rejects unknown flags with exit 2).
- Refined the mechanism prose after Table 2 to state the certified $20$–$22$-column hitting-set fact directly, added an explanatory sentence to the Table 2 caption for rows $0$–$8$, and added a four-item Section 6 (Open Questions).
- Resolved `hyperref` Unicode warnings in section titles (`WARN_COUNT=0`, 6 pages).

## 1.0.1 — 2026-12-23
- Clarified the lower-row twin-pair sufficiency argument in Section 2 to distinguish the four patterns $(a,a,b)$ covered by $M_{21}$ from the four patterns $(a,1-a,b)$ required from the surviving seven rows of $M_2$.
- Upgraded Theorem 6(1) to the exact equality $\delta_{A_{66}}(29) = 2$ by adding the two disjoint missing triples $\{1,2,64\}$ (missing $(0,1,1)$) and $\{0,7,65\}$ (missing $(1,1,1)$) after deleting row $29$.
- Extended Proposition 5 and Table 2 with explicit $28$-column deletion sets for upper rows $r \in \{0, \dots, 8\}$ (`witnesses/upper_rows_delete_sets.json`), establishing $\delta_{C_{29,64}}(r) \le 28 < 32$ across all $21$ upper rows.
- Updated `verification/verify.py` (81 exact integer checks, 0 failures) under strict dual-mode execution (`-I -S -B -W error` and `-I -S -B -O -W error`).
- Aligned `CITATION.cff` (`type: article`, version `1.0.1`, no `date-released`) and the Declarations AI-use statement.

## 1.0.0 — 2026-12-16
- Initial release of the row-deletion fragility and column-deletion recovery study for $C_{29,64}$, $A_{65}$, and $A_{66}$.
- Added exact Hall-expansion proof of $\delta(r) = 32$ for all lower rows $r \in \{21, \dots, 28\}$ of $C_{29,64}$.
- Added constructive upper-row greedy hitting-set recovery bounds for $r \in \{0, \dots, 20\}$.
- Added row-30 recovery and lower-row twin-pair cap verification for $A_{65}$ and $A_{66}$.
- Included standalone pure-integer verifier (`verification/verify.py`, 69 checks, 0 failures) and deterministic 5-page PDF (`paper/main.pdf`).
