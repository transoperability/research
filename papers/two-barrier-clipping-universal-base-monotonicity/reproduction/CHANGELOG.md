# Changelog

## 1.0.1 — 2027-01-01

- Replaced the unsubstantiated "minimal counterexample" claim in the Abstract with explicit counterexamples ($x=11, G_0=(3,7), h=8$ giving $M^*_{\mathrm{env}}:22\to 27$; and the smaller $x=5, G_0=(2,4), h=3$ giving $M^*_{\mathrm{env}}:8\to 9$, zero base clipping, added as Suite 9).
- Added explicit definitions of $M_S(x)$, pivot-free representations $R_{S_0}(w)$, coordinate lower bounds $\mathrm{lb}_{S_0}(g_j)$, optimal coordinate-envelope weight $M^*_{\mathrm{env}}(S_0;x)$, and $q_j(H)$ in Section 1.
- Added a self-contained five-line proof of pure-ray rigidity (Lemma 1), removing the unverified external dependence on the unpublished working note.
- Proved unconditional $\mathrm{lb}_S(h) \ge 1$ in Theorem 1(4), added a complete proof of redundant reduction (Corollary 1(3)), and generalized the two-barrier formula to multi-generator non-redundant batches (Corollary 2).
- Strengthened `verification/verify_self_w2_p01_oq49.py` to check every Table 1 column against expected tuples across all nine suites and added `--negative-env` alongside `--negative` (both exit 1).
- Updated Figure 1 labels ($L_0=4 \to L'_0=1$, $L_1=2 \to L'_1=1$), Open Questions wording, A4 layout, house keywords ordering, author signature, and removed the unminted own-version DOI line and legacy URL-wrapping macros (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.0 — 2026-12-20

- Initial release of "Two-Barrier Clipping, Universal Base Monotonicity, and Envelope Non-Monotonicity under Non-Redundant Extensions".
