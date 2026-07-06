# Methodology Reproducibility Changelog

Date: 2026-06-20

## Section 3 Overview

Section 3 was rebuilt as a matched pair with Appendix A:

- Main text keeps the sequential empirical logic, key equations, local citations, and exact appendix pointers.
- Appendix A now contains replication details, algorithms, parameter grids, support conventions, and implementation checks.
- Appendix B is reserved for signal diagnostics.
- Appendix C is reserved for portfolio and cost robustness.

No empirical method, table value, figure value, or conclusion was changed.

## Section 3.1 Data, Benchmark, and Evaluation Sample

Kept in main text:

- Definitions of `U_t`, `E_t`, benchmark weights, realized-return evaluation, and active-return timing.
- Clear statement that signals, ranks, model fits, and target weights use information available at month-end `t`.
- Common-support limitation and delisting-return caveat.

Moved or expanded in Appendix A:

- Full monthly timeline.
- Missing next-month return treatment.
- Renormalization over `E_t`.
- Algorithm A.1 for information-set and evaluation-support alignment.

Full details:

- Appendix `app:info-set`.

Local citations added:

- Treynor and Black; Grinold; Roll; Jorion.

Own implementation choices identified:

- Common-support evaluation convention.
- Renormalization of benchmark and strategy weights on the same realized-return support.

## Section 3.2 Characteristic-Sorted Benchmark-Relative Factor Portfolios

Kept in main text:

- Four characteristic definitions in words before abbreviations.
- Formula for benchmark-relative active factor vector `q_t^k`.
- Statement that factor vectors are zero-investment before long-only implementation.
- Statement that final portfolios do not hold unconstrained long-short factor portfolios.

Moved or expanded in Appendix A:

- Exact signal definitions and fallbacks.
- Lagging and validity filters.
- Sorting support and top/bottom 30% rule.
- Value-weighting rule.
- Algorithm A.2 for factor portfolio construction.

Full details:

- Appendix `app:factor-construction`.

Local citations added:

- Basu; Rosenberg, Reid, and Lanstein; Fama and French; Jegadeesh and Titman; Carhart; Novy-Marx; Hou, Xue, and Zhang.

Own implementation choices identified:

- Implementing characteristic sorts inside the S&P 500 and around benchmark weights.
- Using top and bottom 30% of valid-signal stocks by count, value-weighted within each leg.

## Section 3.3 Dynamic Factor Allocation With Shrinkage

Kept in main text:

- Static allocation as the baseline.
- Dynamic allocation evaluated relative to the static allocation.
- Static score equation and dynamic shrinkage objective.
- Explicit structure showing that the timing coefficient vector is compressed into four raw factor scores by \(\mathcal C_t:\mathbb R^{d_\theta}\to\mathbb R^4\), then mapped into the long-only factor-weight simplex by \(\mathcal P:\mathbb R^4\to\Delta^3\).
- Interpretation of larger versus smaller `lambda_t`.
- Training, validation, and one-month test logic at a high level.

Moved or expanded in Appendix A:

- Predictor groups.
- Exact coefficient-to-score compression step, including the dimensions of the domain and codomain.
- Standardization rule.
- Full lambda grid.
- Fallback rules.
- Algorithm A.3 for static and dynamic factor allocation.

Full details:

- Appendix `app:factor-timing`.

Local citations added:

- Goyal and Welch; Campbell and Thompson; DeMiguel, Garlappi, and Uppal; Moreira and Muir; Haddad, Kozak, and Santosh; Lehnherr and Mehta.

Own implementation choices identified:

- Shrinkage toward the static factor allocation.
- Validation by return-to-volatility.
- Nonnegative factor-weight clipping and normalization.

## Section 3.4 Bear-Market Probability and Regime-Adjusted Factor Weights

Kept in main text:

- Supervised bear-probability target.
- Statement that this is not a full latent-state asset-pricing model.
- Four-step structure: candidate state variables, training-window predictor selection, elastic-net probability estimation, and probability-to-factor-weight mapping.
- Main-text description of the feature-screening process before logistic estimation.
- Elastic-net logistic-regression description.
- Neutral band and regime-adjusted factor-weight formula.
- Statement that the probability changes factor weights only and does not move the portfolio to cash.

Moved or expanded in Appendix A:

- Bear-label and stress-feature construction.
- Feature screening and coverage rules, including 80% training-window coverage and at most two selected predictors per feature block.
- Elastic-net penalty grid.
- Direction vector.
- Algorithm A.4 for bear probability and regime-adjusted factor weights.

Full details:

- Appendix `app:regime`.

Local citations added:

- Hamilton; Pagan and Sossounov; Ang and Bekaert; Guidolin and Timmermann; Zou and Hastie; Friedman, Hastie, and Tibshirani.

Own implementation choices identified:

- Fixed neutral band around 0.5.
- Fixed direction vector for value, profitability, investment, and momentum.
- Exponential mapping from bear probability to regime-adjusted factor weights.

## Section 3.5 Residual-Return Prediction and Stock-Level Portfolio Adjustment

Kept in main text:

- Rolling residual-target projection.
- Clear distinction between residual target construction and structural asset-pricing claims.
- Statement that realized `f_{t+1}^k` is used only to define realized residual targets, not as information at prediction time.
- Distinction between stock-level residual predictors and factor-timing predictors.
- XGBoost training window and prediction target.
- Plain-English sign-preserving residual-return adjustment.

Moved or expanded in Appendix A:

- Rolling-window length and minimum observations.
- Residual winsorization and standardization.
- Stock-level feature groups.
- XGBoost hyperparameters.
- Month-level weighting.
- Algorithm A.5 for residual prediction and sign-preserving adjustment.

Full details:

- Appendix `app:residual`.

Local citations added:

- Gu, Kelly, and Xiu; Chen and Guestrin; Daniel and Titman; Brennan, Chordia, and Subrahmanyam; Blitz, Huij, and Martens; Womack; Jegadeesh et al.

Own implementation choices identified:

- Predicting factor-adjusted residual returns rather than raw returns.
- Applying forecasts only as a sign-preserving residual-return adjustment.
- Keeping the residual model subordinate to the benchmark-relative active book.

## Section 3.6 Portfolio Construction and Performance Measures

Kept in main text:

- Definition of active budget `B`.
- Long-only normalization `N_+`.
- Implemented weights after clipping and renormalization.
- Active return, tracking error, information ratio, active share, return-adjusted turnover, transaction-cost haircut, and return-to-volatility statistic.

Moved or expanded in Appendix A:

- Active-budget grid.
- Static, dynamic, regime-adjusted, and full strategy construction.
- Fallback behavior when long-only normalization is infeasible.
- Transaction-cost grid.
- Algorithm A.6 for monthly portfolio formation and performance evaluation.

Full details:

- Appendix `app:portfolio`.

Local citations added:

- Treynor and Black; Grinold; Roll; Jorion; Cremers and Petajisto; DeMiguel, Garlappi, and Uppal; Balduzzi and Lynch; Novy-Marx and Velikov.

Own implementation choices identified:

- Active-budget grid of 0.25, 0.30, 0.40, 0.50, 0.75, and 1.00.
- Long-only clipping and renormalization after active positions are added.
- Proportional one-way transaction-cost robustness grid.

## Appendix Boundary Changes

Appendix A:

- Renamed to `Implementation and Replication Details`.
- Expanded into a reproducibility appendix with a replication map, checklist, and Algorithms A.1-A.6.

Appendix B:

- Kept as auxiliary signal diagnostics only.
- Contains factor-timing and residual-return diagnostics.

Appendix C:

- Kept as robustness only.
- Contains stress-window results, total wealth, and the complete transaction-cost grid.

## Final Checks

- Main-text methodology now points to Appendix A.1-A.6 exactly.
- Results point to Appendix B.1 and B.2 exactly.
- Results and robustness point to Appendix C.1-C.3 exactly.
- No vague main-text appendix references remain.
- `latexmk -pdf -interaction=nonstopmode main.tex` completed successfully.
- The compiled PDF is `latex/main.pdf`.
- Total PDF length is 50 pages.
- References begin on PDF page 31; Appendix A begins on PDF page 36.
- Main narrative remains within the requested 25-30 page range before references and appendices.
