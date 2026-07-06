# Introduction Organic Embedding Changelog

## Scope

- Edited only Section 1 Introduction in `latex/main.tex`.
- No methods, empirical results, tables, figures, formulas, abstract, literature review, discussion, conclusion, or appendix content was changed.

## Paragraphs Rewritten

- Reworked the opening motivation paragraph to connect passive indexing, the difficulty of benchmark outperformance after costs, and the S&P 500 index-enhancement setting.
- Recast the research-object paragraph around the long-only S&P 500 benchmark-relative portfolio, active-budget constraints, and benchmark-relative evaluation metrics.
- Rewrote the empirical-design paragraph so that the factor, timing, regime, and residual-return components are introduced with literature support in the same flow.
- Replaced the mechanical standalone literature checklist with a concise empirical-contribution paragraph.

## Citations Embedded

- Active-management difficulty after costs: `sharpe1991`, `fama2010`.
- Benchmark-relative active-management metrics: `treynor1973`, `grinold1989`, `roll1992`, `cremerspetajisto2009`.
- Factor characteristics: `fama1993common`, `carhart1997persistence`, `novymarx2013`, `fama2015five`, `hou2015digesting`.
- Return predictability, timing, and shrinkage motivation: `goyalwelch2008`, `campbell2008predicting`, `demiguel2009optimal`, `moreira2017volatilitymanaged`.
- Regime-dependent allocation: `hamilton1989new`, `ang2002international`, `guidolin2007asset`.
- Machine-learning residual-return prediction: `gu2020empirical`, `chen2016xgboost`.
- Transaction-cost robustness: `balduzzilynch1999`, `novymarxvelikov2016`.

## Verification

- The phrase `borrowed elements` was removed from the Introduction, and the `borrowed parts` wording was replaced with an integrated contribution statement.
- The main findings paragraph and all reported result numbers were left unchanged.
- The LaTeX document compiled successfully with BibTeX through `latexmk -pdf -interaction=nonstopmode main.tex`.
- No missing citations, undefined references, or `??` markers were found in the compiled audit.
- The Introduction remains below 3 pages, and the main text remains within 25--30 pages.
