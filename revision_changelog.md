# Revision Changelog

Date: 2026-06-20

## Source Files Used

- Requested thesis PDF `main(10).pdf` was not found in the local workspace search.
- Requested annotated PDF `Yilin-FD(1).pdf` was not found in the local workspace search.
- Current thesis source and compiled PDF used: `latex/main.tex` and `latex/main.pdf`.
- Annotated supervisor PDF used for annotation extraction: `/Users/yilinzhou/Desktop/Yilin-FD.pdf`.

## Supervisor Annotation Pass

- Re-extracted annotations from `/Users/yilinzhou/Desktop/Yilin-FD.pdf` with PyMuPDF.
- Updated `supervisor_comments_action_plan.md` with 58 extracted annotation items.
- Status labels used in the action plan: `resolved`, `partly resolved`, and `not applicable`.
- Comments about excess-return efficiency testing are marked `partly resolved` because the thesis now reports a total-return-to-volatility statistic and explains that formal excess-return efficiency inference would require excess returns and a suitable inference procedure.

## Main Text and Appendix Changes

- Condensed the introduction, literature review, methodology prose, results interpretation, discussion, and conclusion without changing the empirical design.
- Moved the crisis-window performance table from the main text to Appendix C.
- Preserved the detailed diagnostics and full transaction-cost grid in the appendix.
- Added explicit notation and wording for the evaluation support:
  - `U_t` is the investable S&P 500 universe.
  - `E_t` is the realized common support with valid next-month returns.
  - Benchmark and enhanced returns are evaluated on the same realized support.
  - The limitation is now stated: this convention avoids artificial missing returns but may not fully capture delisting-return economics.
- Clarified that the residual projection defines a prediction target and is not a spanning or asset-pricing claim.
- Revised Section 3.3 to show the full timing structure: high-dimensional timing coefficients are converted into four raw factor scores and then normalized into a four-element dynamic factor-weight vector.
- Added explicit dimensions in Section 3.3: \(\mathbf f_{t+1}\in\mathbb R^4\), \(\widehat{\boldsymbol\Sigma}_{f,t}\in\mathbb R^{4\times4}\), \(\mathbf g_{t+1}\in\mathbb R^{d_\theta}\), \(\widehat{\boldsymbol\Sigma}_{g,t}\in\mathbb R^{d_\theta\times d_\theta}\), and \(\mathcal C_t:\mathbb R^{d_\theta}\to\mathbb R^4\).
- Revised Section 3.4 to show the regime-model structure: candidate state variables are screened inside the training window before elastic-net probability estimation and probability-to-factor-weight mapping.
- Replaced unclear strategy terminology with descriptive names:
  - Static factor allocation
  - Dynamic factor allocation
  - Regime-adjusted dynamic allocation
  - Full strategy with residual-alpha adjustment

## Metrics and Tables

- Kept turnover return-adjusted in the implementation: previous weights are drifted by realized returns before monthly turnover is computed.
- Regenerated cost tables from the return-adjusted turnover outputs.
- Removed the `Positive months` column from the Newey-West active-return inference table.
- Kept return-to-volatility as the absolute risk-adjusted statistic and avoided describing it as an excess-return statistic.
- Renamed exhibit-script internals from legacy `sharpe` usage to `ret_to_vol`.
- Renamed the rolling risk-adjusted performance figure asset to `rolling_ret_to_vol_ir`.

## Final Verification

- `latexmk -pdf -interaction=nonstopmode main.tex` completed successfully.
- Final compiled file: `latex/main.pdf`.
- Total PDF length: 50 pages including title page, references, and appendices.
- Introduction through conclusion remains within the requested 25-30 page range.
- References start on PDF page 31.
- Appendix A starts on PDF page 36.
- Abstract word count: 187 words.
- Banned-expression scan over `latex/*.tex`, `latex/sections`, `scripts`, and `alpha_out/exact_holdings_rr_alpha_summary.csv` returned no matches.
- Terminology scan shows no remaining occurrences of the requested banned or confusing terms in the LaTeX source.
- Generated tables and exhibit-script outputs use return-to-volatility / `ret_to_vol`.
- PDF compile completed after expanding Appendix A; the current visual QA status is recorded in `appendix_cross_reference_audit.md`.

## Notes

- The current numerical results were preserved; no new empirical method or unreported result was introduced.
- The source code currently evaluates factor ranks and strategy returns on the common observed-return support. The thesis now states this convention directly rather than silently implying full-universe return availability.
