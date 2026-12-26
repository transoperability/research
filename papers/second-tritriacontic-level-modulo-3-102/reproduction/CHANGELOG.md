# Changelog

## 1.0.1 — 2026-12-25
- Clarified the truncation-window scope (`0 <= k <= 119`) across the Abstract, Section 2, Table 1, Figure 1 caption/title, and Open Questions. Corrected the $Q_9(\sigma)^{33} \bmod 9$ interval label from `[66,117]` (52 integers) to the active window `[66,119]` (54 integers; occupied degrees span `[66,117]`, with `118, 119` as gaps).
- Added the exact untruncated $Q_9(\sigma)^{33} \bmod 9$ expansion (39 nonzero terms spanning `[66,132]`, split `(21,9,9)`, $v_3$ counts `(15,24)`, and the 11 terms beyond $k = 119$) to both manuscript and verifier (`Q9_33_untruncated_39`).
- Qualified the quintuple closure ($m = 28..32$) as window-frozen on $0 \le k \le 119$.
- Added complete definitions in Section 1: the Ferrari-type Hensel recursion encoded in `hensel_S_mod`, $d(\sigma) = (y(\sigma)-\gamma(\sigma))/27$, $Q(\sigma)$ and $Q_9(\sigma) \equiv \sigma^2 + 2\sigma^3 + 2\sigma^4 + 6\sigma^5 \pmod 9$, $P_0(B)$, $S_1(B)$, $e_2(B)$, $d(B) = BS_1(B) - B^2 e_2(B)$, $d_{21} = d(B_{21})$, and the unit-part notation $u_{3^r}$.
- Added citation to the preceding tritriacontic debut record (Concept DOI `10.5281/zenodo.25540296`, v1.0.0 `10.5281/zenodo.25540297`) and connected $v_3(d_{21}) = 104 = 5 \cdot 21 - 1$ to the Wolstenholme-type multiple harmonic sum depth in Zhao (2008) and Rosen (2013).
- Generalized Catalan vanishing from $m \in \{34, 35\}$ to every $m \ge 34$ via $v_3(c_m) = 3m - 3 + v_3(C_{m-1}) \ge 3m - 3 \ge 99$.
- Upgraded verifier (76 → 77 checks): rejected unknown CLI arguments and out-of-range `--mutate` values with exit 2; replaced `--mutate 2` with a real data mutation perturbing `Q_dict_33[2]` by `+1` (7 failures caught, exit 1).
- Updated Page 1 metadata with Concept DOI `10.5281/zenodo.25541901`, previous version v1.0.0 `10.5281/zenodo.25541902`, both `transoperability.com` and `transoperability.org`, `pdfauthor={Henry Chan Jung}`, topical `pdfkeywords`, and standardized clickable DOI links.

## 1.0.0 — 2026-12-22
- Initial release of the second tritriacontic level modulo $M_Y = 3^{102}$ ($M_D = 3^{99}$).
- Records the balanced $(6,6,6)$ surge of $Q_9(\sigma)^{33} \bmod 9$ to $28/54$ (split $(16,6,6)$), the $49/120$ truncation jump at $m \le 32$, and frozen quintuple closure ($m=28..32$) under the $B_{21}$ engine.
