# Auxiliary Enzyme-Kinetics Identities (Preserved Companion Notes)

Per editorial scoping, the main manuscript focuses on the dimensionless Haldane 1:1 rational level-set root structure and its general relative-height $t$ inversion law. The three companion single-enzyme algebraic identities are preserved here for archival completeness:

1. **Generalized Cheng–Prusoff Mixed-Inhibition IC50 Law & Two-Point Inversion**:
   - $\mathrm{IC}_{50}(x) = \frac{(1+x)K_i K_i'}{K_i' + x K_i}$, with $\frac{\mathrm{d}\,\mathrm{IC}_{50}}{\mathrm{d}x} = \frac{K_i K_i'(K_i' - K_i)}{(K_i' + x K_i)^2}$.
   - Positive-cone realizability window for $(c_1, c_2)$ at $0 < x_1 < x_2$: $\frac{1+x_1}{1+x_2} < \frac{c_1}{c_2} < \frac{x_2(1+x_1)}{x_1(1+x_2)}$.
   - Dose-independent competitive/uncompetitive crossover at $x_{\mathrm{cross}} = K_u / K_c$.

2. **Reversible Michaelis–Menten–Haldane Flux Ceiling**:
   - $v(s, p) = \frac{V_f x (1 - \Gamma)}{1 + x(1 + (V_f/V_r)\Gamma)}$ with $K_{\mathrm{eq}} = \frac{V_f K_P}{V_r K_S}$ and $\Gamma = \frac{p/s}{K_{\mathrm{eq}}} \in (0,1)$.
   - Under fixed total capacity $V_f + V_r = V_{\mathrm{tot}}$, $v_{\mathrm{sat}}(\Gamma) \le V_{\mathrm{tot}} \frac{1 - \sqrt{\Gamma}}{1 + \sqrt{\Gamma}}$, uniquely attained at $V_f / V_r = 1/\sqrt{\Gamma}$.

3. **Briggs–Haldane Conservation Law & Elasticities**:
   - $\frac{K_d}{K_m} + \frac{k_{\mathrm{cat}}/K_m}{k_1} = 1$, with $\frac{K_d}{K_m} = \frac{1}{1+\kappa}$ and $\eta_{\mathrm{cat}} = \frac{\kappa}{1+\kappa}$ ($\kappa = k_{\mathrm{cat}}/k_{-1}$).
   - Substrate-independent elasticity ratio $-S_{k_{-1}}/S_{k_1} = \frac{1}{1+\kappa} = \frac{K_d}{K_m}$.
