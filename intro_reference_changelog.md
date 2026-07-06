# Introduction Reference Changelog

## Scope

- Edited only Section 1 Introduction in `latex/main.tex`.
- No methodology, empirical results, tables, figures, abstract, literature review, discussion, conclusion, or appendix text was changed in this revision.

## Citations Added

- Factor-characteristics paragraph: added citations supporting earnings yield/value, momentum, profitability, and investment characteristics: `fama1993common`, `jegadeesh1993returns`, `carhart1997persistence`, `novymarx2013`, `fama2015five`, and `hou2015digesting`.
- Borrowed-elements paragraph, active-management sentence: added citations for benchmark-relative active-management metrics: `treynor1973`, `grinold1989`, `roll1992`, and `cremerspetajisto2009`.
- Borrowed-elements paragraph, predictability/timing/shrinkage sentence: added citations for out-of-sample validation, factor timing, and shrinkage/estimation-error concerns: `goyalwelch2008`, `campbell2008predicting`, `demiguel2009optimal`, `haddad2020factor`, and `moreira2017volatilitymanaged`.
- Borrowed-elements paragraph, regime sentence: added citations for regime-dependent allocation and bear-market probability inputs: `hamilton1989new`, `ang2002international`, and `guidolin2007asset`.
- Borrowed-elements paragraph, machine-learning sentence: added citations for nonlinear residual-return prediction and XGBoost: `gu2020empirical` and `chen2016xgboost`.
- Borrowed-elements paragraph, transaction-cost sentence: added citations for turnover and cost-adjusted performance: `balduzzilynch1999` and `novymarxvelikov2016`.

## Verification

- The LaTeX document compiled successfully with BibTeX through `latexmk -pdf -interaction=nonstopmode main.tex`.
- All new citation keys are already present in `latex/references.bib` and compile without missing-citation errors.
- No undefined references or `??` markers were found in the compiled checks.
- The Introduction does not exceed 3 pages; Section 1 starts on page 4 and Section 2 starts on page 6.
- The main text remains within 25--30 pages; Section 1 starts on page 4 and References start on page 33.
- Section 2 still contains the fuller literature explanation through its benchmark-relative active management, factor portfolios, return predictability/factor timing, regime allocation, machine learning, and implementation subsections.
