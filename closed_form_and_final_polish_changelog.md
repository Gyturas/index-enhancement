# Closed Form and Final Polish Changelog

- Added the closed-form dynamic factor-allocation shrinkage estimator in Section 3.3:
  \[
  \widehat{\boldsymbol\theta}_t(\lambda)
  =
  (\widehat{\boldsymbol\Sigma}_{g,t}+\lambda I_M+10^{-8}I_M)^{-1}
  (\widehat{\boldsymbol\mu}_{g,t}+\lambda\boldsymbol\theta^{\mathrm{static}}_t).
  \]
- Appendix A.3 was updated with the corresponding first-order condition and the linear system that yields the closed-form solution.
- Section 3.2 wording was polished by replacing "borrowed from" with "taken from" and replacing "active directions" with "stock-level active-weight vectors"; the same terminology was aligned once in Section 2.2.
- Section 3.6's factor-weight-to-stock-weight mapping was preserved, including both the vector formula and the element-by-element formula.
- No empirical methods, results, tables, figures, appendix structure, conclusions, or numerical values were changed.
- The thesis compiles successfully.
