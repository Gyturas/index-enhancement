# Final Mapping and Terminology Changelog

- Section 3.2 now states explicitly that the characteristic-sorted benchmark-relative factor portfolios are stock-level benchmark-relative active-weight vectors, not final portfolio holdings, and that they are later combined using static, dynamic, or regime-adjusted factor weights in Section 3.6.
- Section 3.6 now makes the factor-weight-to-stock-weight mapping explicit: each factor weight is assigned to a factor-portfolio vector, the weighted sum produces the stock-level active vector, the active-budget parameter scales that stock-level active vector, and the long-only map produces the implemented long-only portfolio.
- Section 3.6 also clarifies that the full strategy applies the sign-preserving residual-return adjustment at the stock level only after the regime-adjusted factor weights have already been mapped into implemented stock-level holdings.
- Appendix A.6 was updated to mirror the replication sequence, including the stock-level formula \(a^v_{n,t}=\sum_{k\in\mathcal K}\omega^v_{k,t}q^k_{n,t}\), the active-budget step, the long-only normalization step, and the full-strategy residual-return adjustment step.
- The factor-weight-to-asset-weight mapping is now explicit in both the main methodology and the replication appendix.
- No empirical methods, result values, tables, figures, appendix structure, or conclusions were changed.
- Terminology audit confirmed the banned terms are absent from the thesis source, except for the allowed future-work use of Sharpe-ratio comparison tests.
- The thesis compiles successfully with resolved references and citations.
