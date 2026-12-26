# Changelog

## Version 1.0.1 (December 2026)

Following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25577844`; concept DOI `doi:10.5281/zenodo.25577843`), this revision applies the following corrections and clarifications:

- **Reference attributions:** Corrected section and statement citations to Alon, Grabarz, Grytczuk, and Więcławska (`arXiv:2612.09956v1`) from Section 4.6 to Section 4.7, Proposition 4.12 (walk-to-EF1) and Conjecture 4.13 (antipodal walk in $\mathcal{G}_{k+1}(N)$) across the Abstract, Introduction, Section 5, Bibliography, and `README.md` (preserving Section 4.6 references for Proposition 4.9 and Question 4.11).
- **Prior-art scope:** Clarified the archive search statement in Section 1 to note a competing claimed formal proof outside arXiv/Zenodo (with audits pending and no public date) and a formalization of $k=1$, disclaiming priority.
- **Sharpness wording and original walk citation:** Refined the Abstract, Proposition 3, Section 4, Section 6, and `README.md` to state that the bound cannot be lowered uniformly to $k$ and to cite the length-6 walk in Section 4.7 of `arXiv:2612.09956v1` alongside the explicit length-7 walk in Table 1 and length-14 walk on $N_1$.
- **Proof and exposition clarifications:** Added explicit notes on zero-length sign-$0$ intervals in Lemma 5, the $v(A)=v(B)$ tie case in Section 1, colour-relabelling-only canonicalization in Section 5, and the trivial vertex-count upper bound $\prod_{c=1}^k \binom{n_c}{n_c/2}$ in Section 6.
- **Metadata and script hygiene:** Replaced organizational PDF metadata keywords with subject keywords, cleaned up an informal scratch comment in `scripts/verify_necklace_flip_walk.py`, removed the duplicate trailing DOI line in `README.md`, and synchronized all package byte sizes, SHA-256 hashes, and `SHA256SUMS.txt` entries.

## Version 1.0.0 (December 2026)

- Initial release (`doi:10.5281/zenodo.25577844`).
