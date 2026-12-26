# Changelog

## 1.0.3 (2026-12-24)

Revisions addressing post-release review:

- **Explicit definition of $\mathfrak g_0$, $\mathfrak g_1$, and Tanaka (1970) reference:** Defined $\mathfrak g_0 \subset \mathfrak{der}_0(\mathfrak m)$ explicitly as degree-$0$ derivations preserving the splitting $\mathfrak m_{-1} = E \oplus V$, and $\mathfrak g_1$ as its degree-$1$ prolongation. Added Remark comparing restricted vs. unrestricted classical Tanaka dimensions on $(3,5)$ (short-only $(3,1)$ vs. $(4,3)$, long-only $(4,2)$ vs. $(5,5)$, dual $(3,1)$ under both) and added N. Tanaka (1970), *J. Math. Kyoto Univ.* 10, 1--82 (`doi:10.1215/kjm/1250523814`) to the bibliography.
- **Completion scope and proof closures:** Defined the completion scope explicitly in Section 1; justified $[e, [c_{1,a_1}, c_{2,a_2-a_1-1}]] = 0$ in Theorem 1; cited the baseline concept DOI (`doi:10.5281/zenodo.25066510`) in Theorem 2(1); replaced the incomplete uniqueness sentence in Theorem 2(3) (which had referenced an undefined $\beta_e$) with a complete case-by-case proof using $[v_1,v_2]=0$, $[v_2,c_{1,1}]=0$, $[v_i,c_{i,1}]=0$, $[e,c_{i,a_i}]=0$, and $[v_i,c_{i,a_i}]=w_i$; and explicitly verified $(v_1, c_{2,a_1+1})$ and $(c_{1,j}, c_{2,m})$ in Theorem 2(4).
- **Extended checks and verifier note:** Recorded extended long-only checks $(2,7),(4,7),(3,9)$ (all $(4,2)$ under the restricted definition) and documented that the retained byte-identical verifier ignores CLI flags such as `--negative`.
- **Metadata & house alignment:** Added Concept DOI `doi:10.5281/zenodo.25289582` and both author URLs (`.com` and `.org`) on page 1, ordered keywords topic-first, switched arXiv links to `/abs/` form, refined Open Questions notation (removing undefined $E_e$), cleaned Acknowledgments, and updated `CITATION.cff` (`type: article`, `license: CC-BY-4.0`, no `date-released`).

## 1.0.2 (2026-12-23)

- Prior release (`doi:10.5281/zenodo.25548210`).

## 1.0.1 (2026-12-17)

- Prior release (`doi:10.5281/zenodo.25321290`).
