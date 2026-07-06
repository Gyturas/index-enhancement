# Appendix Cross-Reference Audit

Date: 2026-06-20

## Scope

Audited files:

- `latex/main.tex`
- `latex/sections/model_methodology.tex`
- `latex/sections/appendix.tex`

Compiled PDF:

- `latex/main.pdf`

## Appendix Subsection Map

| Appendix item | Main-text reference | Replication/detail status | Remaining limitation |
|---|---|---|---|
| Appendix A, Implementation and Replication Details (`app:replication-details`) | Section 3 opening paragraph, `latex/sections/model_methodology.tex` | Contains the replication roadmap, Appendix Table A.1, and checklist. | Appendix A is longer by design; main text stays condensed. |
| Appendix Table A.1, Replication map (`tab:replication-map`) | Section 3 opening paragraph mentions Appendix A roadmap; table maps Sections 3.1-3.6 to A.1-A.6. | Sufficient as a navigation table. | It is a map, not a substitute for the detailed subsections. |
| Appendix A.1, Information Set and Evaluation Support (`app:info-set`) | Section 3.1, `latex/sections/model_methodology.tex` | Defines `U_t`, `E_t`, timing, missing-return treatment, renormalization, and Algorithm A.1. | Common-support evaluation may not fully capture delisting-return economics. |
| Appendix A.2, Characteristic Definitions and Factor Construction (`app:factor-construction`) | Section 3.2, `latex/sections/model_methodology.tex` | Defines signals, valid-signal filters, sorting support, top/bottom 30% rule, value weighting, and Algorithm A.2. | The 30% threshold is a fixed implementation choice, not a tuned optimum. |
| Appendix A.3, Static and Dynamic Factor Allocation (`app:factor-timing`) | Section 3.3, `latex/sections/model_methodology.tex` | Gives static allocation, predictor groups, standardization, validation structure, lambda grid, fallback rules, and Algorithm A.3. | Auxiliary IC evidence is diagnostic only and remains in Appendix B.1. |
| Appendix A.4, Bear Probability and Regime-Adjusted Factor Weights (`app:regime`) | Section 3.4, `latex/sections/model_methodology.tex` | Gives bear target, feature groups, screening, elastic-net grid, neutral band, direction vector, and Algorithm A.4. | Regime labels are constructed rather than directly observed. |
| Appendix A.5, Residual-Return Prediction and Sign-Preserving Adjustment (`app:residual`) | Section 3.5, `latex/sections/model_methodology.tex` | Gives rolling residual target, feature groups, XGBoost hyperparameters, training window, month weighting, and Algorithm A.5. | Residual-return forecasts are used only as a constrained adjustment, not as a standalone stock-selection portfolio. |
| Appendix A.6, Portfolio Formation and Performance Evaluation (`app:portfolio`) | Section 3.6, `latex/sections/model_methodology.tex` | Gives active-budget grid, long-only normalization, strategy variants, returns, tracking error, information ratio, active share, turnover, cost formula, and Algorithm A.6. | Transaction costs remain proportional and do not model market impact, taxes, or capacity. |
| Appendix B.1, Factor-Timing Diagnostics (`app:factor-ic`) | Section 4.1, `latex/main.tex` | Contains factor IC definition and cumulative IC figure. | Diagnostics do not replace implemented dynamic-versus-static portfolio evaluation. |
| Appendix B.2, Residual-Return Diagnostics (`app:residual-ic`) | Section 4.3, `latex/main.tex` | Contains Pearson IC, Spearman IC, residual spread table/figure context. | Diagnostics support but do not replace the quintile table and implemented portfolio effect. |
| Appendix C.1, Stress-Window Results (`app:stress`) | Section 4.4, `latex/main.tex` | Contains stress-window performance table. | Descriptive robustness evidence only, not a test of market-timing ability. |
| Appendix C.2, Cumulative Total Wealth (`app:wealth`) | Section 4.4, `latex/main.tex` | Contains total-wealth figure for benchmark and enhanced strategies. | Main text emphasizes cumulative active return because the thesis is benchmark-relative. |
| Appendix C.3, Complete Transaction-Cost Grid (`app:cost-grid`) | Section 5, `latex/main.tex` | Contains complete transaction-cost grid across active budgets and cost assumptions. | Cost model is simple proportional one-way cost. |

## Orphan Check

No appendix subsection is orphaned. Each required appendix label has at least one explicit main-text reference:

- `app:info-set`
- `app:factor-construction`
- `app:factor-timing`
- `app:regime`
- `app:residual`
- `app:portfolio`
- `app:factor-ic`
- `app:residual-ic`
- `app:stress`
- `app:wealth`
- `app:cost-grid`

## Vague-Reference Check

Searches over the LaTeX source found no remaining generic appendix references. Main-text appendix references now use exact labels such as `Appendix~\ref{app:factor-timing}`.

## Compile And Numerical Check

- `latexmk -pdf -interaction=nonstopmode main.tex` completed successfully.
- No undefined references or citation warnings remain in `latex/main.log`.
- Total PDF length: 50 pages.
- References begin on PDF page 31.
- Appendix A begins on PDF page 36.
- Main narrative remains within the 25-30 page target before references and appendices.
- Key result numbers were preserved: benchmark return 9.25%, full-strategy return 12.78%, tracking error 3.40%, information ratio 0.927, turnover 15.35%, active share 40.93%, active-budget-1.00 break-even cost 170.1 bps, and 50 bps net return 11.79%.

## Visual QA

- `pdftoppm` was not available in the local environment, so key pages were rendered with PyMuPDF.
- Rendered pages inspected: Section 3 pages, the revised Section 3.3/3.4 pages, Appendix A opening page, Appendix A.3/A.4 implementation-detail pages, Appendix B opening/diagnostics page, Appendix C stress/wealth page, and the landscape transaction-cost grid page.
- Appendix Table A.1 renders with appendix numbering.
- The landscape transaction-cost table renders on the same page as the C.3 heading and is readable.
- No clipped text, broken tables, or unreadable figure/table captions were found in the inspected pages.

## Terminology Check

The LaTeX source was searched for the requested banned or confusing terminology. No occurrences remain in the LaTeX source.
