# Active Mutual Fund Literature Changelog

## Scope

- Added a concise active-mutual-fund performance motivation to the Introduction and Section 2.1 only.
- No empirical methods, result numbers, tables, figures, appendix structure, or conclusions were changed.

## Introduction Addition

- Added one citation sentence to the opening Introduction paragraph in `latex/main.tex`.
- The sentence motivates benchmark-relative, cost-aware index enhancement using the difficulty of persistent outperformance after costs, citing `sharpe1991` and `fama2010`.

## Section 2.1 Addition

- Added one short paragraph to Section 2.1, `Benchmark-Relative Active Management`.
- The paragraph links Jensen's alpha, Sharpe's arithmetic of active management, and Fama-French mutual-fund evidence to the thesis focus on active return, tracking error, turnover, active share, and transaction costs.

## BibTeX Entries

- Reused existing entry: `sharpe1991`.
- Added missing entries: `jensen1968` and `fama2010`.

## Verification

- The LaTeX document compiled successfully with BibTeX through `latexmk -pdf -interaction=nonstopmode main.tex`.
- All citation keys resolve, and `jensen1968`, `sharpe1991`, and `fama2010` appear in the compiled bibliography.
- No undefined references, missing citations, or `??` markers were found in the compiled audit.
- The Introduction remains below 3 pages; Section 1 starts on page 4 and Section 2 starts on page 6.
- The main text remains within 25--30 pages; Section 1 starts on page 4 and References start on page 33.
- No banned terminology was introduced.
