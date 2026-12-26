# GIANTS — Prior Art & Literature Boundaries

1. **Keliher & Sui (2005 / 2007):** *Exact Maximum Expected Differential and Linear Probability for Two-Round Advanced Encryption Standard* (IET Information Security 2007). Established exact 2-round $\text{MEDP}_2(1 \to 4) = 53 \times 2^{-34}$ and 4-round upper bound $\text{MEDP}_4 \le 2^{-113.09}$.
2. **Dinur (2025, `ePrint 2025/1326` + WCC 2026):** *New Techniques for Analyzing Differentials with Application to AES*. Notes explicitly that Keliher–Sui's 4-round bound ($\approx 2^{-114}$) remains the best known dedicated upper bound and no tighter dedicated 5-round $\text{MEDP}_5$ upper bound is known.
3. **Boura, Derbez & Germon (ToSC 2025, DOI `10.46586/tosc.v2025.i1.515-541`):** *Extending the Quasidifferential Framework: From Fixed-Key to Expected Differential Probability*. Applies QDTM to related-key AES trails; single-key 5-round optimal trail exact key-schedule EDP remains open.
4. **Wang, Feng et al. (`ePrint 2023/316` = IEEE TIT 2024):** Proved absence of 5-round single-key impossible differentials in AES (impossible-differential direction is closed; exact probability direction remains open).

STATUS: COMPLETE
