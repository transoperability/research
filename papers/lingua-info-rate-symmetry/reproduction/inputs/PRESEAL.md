# PRESEAL — LINGUA_INFO_RATE_SYMMETRY (Pre-Execution Hypothesis Commitment)

- **Timestamp:** 2026-12-02 01:07 KST
- **Target:** Word-boundary conditional-entropy truncation symmetry and oral recording heterogeneity in Coupé, Oh, Dediu & Pellegrino (2019), *Science Advances* 5(9):eaaw2594 (`PMC6984970`, `keruiduo/SupplMatInfoRate`).
- **Rule:** Committed prior to running ANY cross-word entropy calculation, ablation script, or parallel-corpus measurement.

## Falsifiable Hypotheses

1. **P1 (Baseline Reproduction & Provenance Discrepancy Audit):**
   Recompute from `InfoRateData.csv` exact `NS`, `SR`, `ShE`, `ID`, `ShIR`, `IR`, and `NSVR (SDIR)` summary statistics (`mean`, `SD`, `CV`, Pearson `r`, Spearman `rho`), verify agreement with `InfoRate.html`, document the exact `2,288` vs published-text `2,265` row-count discrepancy, and partition the `17` languages cleanly by (a) oral source (*Multext* `DEU, ENG, ITA` vs `14` newly recorded languages) and (b) written corpus type (`7` word-frequency dictionaries vs `10` running-text corpora).

2. **P2 (Within-Word Drop Anti-Correlation with Published `ID`):**
   Define within-word mutual information gain $\Delta_{\text{within}}(L) := \mathrm{ShE}(L) - \mathrm{ID}(L)$.
   - **Prediction:** $\Delta_{\text{within}}(L)$ strongly anti-correlates with published $\mathrm{ID}(L)$ across the 17 languages ($r(\mathrm{ID}, \Delta_{\text{within}}) < -0.50$), with agglutinative/long-word languages (`EUS, FIN, HUN, TUR`) capturing $\ge 3.4$ bits/syllable while isolating/short-word languages (`VIE, YUE, THA, CMN`) capture $\le 2.0$ bits/syllable inside words.
   - **Falsification:** $r(\mathrm{ID}, \Delta_{\text{within}}) \ge -0.25$.

3. **P3 (Cross-Word Boundary Leakage & Symmetry Re-evaluation on Independent Parallel UDHR Corpora):**
   Download the independent parallel `udhr.zip` corpus (`nltk/nltk_data`) covering Coupé 2019 languages. For every matched language, build an orthographic/CV-syllable tokenizer and measure on matched parallel prose:
   - Unigram entropy $H_0(L)$,
   - Word-boundary-truncated conditional entropy $H_{\text{within}}(L)$ (previous syllable within word, `NULL` at word start — matching Coupé Eq. (4)),
   - Cross-word conditional entropy $H_{\text{cross},1}(L)$ (previous syllable unconstrained across word boundaries) and order-2 $H_{\text{cross},2}(L)$,
   - Word-initial boundary density $p_{\text{init}}(L)$ (words / syllables).
   - **Predictions:**
     - **P3a:** Monotonic hierarchy $H_0(L) \ge H_{\text{within}}(L) \ge H_{\text{cross},1}(L) \ge H_{\text{cross},2}(L)$ holds for `100%` of matched languages.
     - **P3b:** Cross-word boundary leakage $\delta_{\text{cross}}(L) := H_{\text{within}}(L) - H_{\text{cross},1}(L)$ correlates positively with boundary density $p_{\text{init}}(L)$ ($r > 0.50$), demonstrating asymmetric blind-spot truncation between isolating/short-word and agglutinative languages.
     - **P3c:** Apply the measured language-specific proportional/additive boundary leakage factors to Coupé 2019 `ID(L)` and test whether cross-word `IR_corr` widens `IR CV` beyond `13.0%` OR attenuates `|r(SR, ID)|` (report the exact measured direction honestly without post-hoc adjustment).

4. **P4 (Oral Recording & Corpus-Type Ablations):**
   Recompute `SR CV`, `IR CV`, `ShIR CV`, and `r(SR, ID)` for: (i) full `2,288` rows, (ii) excluding the `3` *Multext* languages (`DEU, ENG, ITA`, leaving `2,099` rows), (iii) running-text (`10` languages) vs frequency-dictionary (`7` languages), and (iv) speaker-level averages (`170` speakers) vs unaggregated text readings (`2,288`).
   - **Prediction:** Excluding *Multext* reduces `SR CV` below `17.3%`, and corpus-type partitioning reveals whether *Multext* or word-frequency truncation drives the apparent `13.0%` `IR` tightness.

5. **P5 (Lean 4.35.0 `Init` Formalization & Independent `-I -B -O` Verification):**
   Formalize exact integer/rational conditioning-truncation ceiling laws, uniform vs non-uniform CV invariance lemmas, and the 17-language exact baseline inequalities in Lean 4 (`0 sorryAx`), plus independent pure-stdlib `/usr/bin/python3 -I -B -O` verifier with `known-bound control` and `tamper-rejection control`.
