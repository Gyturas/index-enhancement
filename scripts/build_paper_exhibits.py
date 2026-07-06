from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullFormatter


ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "latex" / "figures" / "results"
TAB_DIR = ROOT / "latex" / "tables" / "results"
ALPHA_DIR = ROOT / "alpha_out"
FIG_DIR.mkdir(parents=True, exist_ok=True)
TAB_DIR.mkdir(parents=True, exist_ok=True)

FACTOR_OOS = ROOT / "factor_timing_out" / "factor_timing_longrun_oos.csv"
FACTOR_IC = ROOT / "factor_timing_out" / "factor_timing_longrun_factor_ic.csv"
LAMBDA_HISTORY = ROOT / "factor_timing_out" / "factor_timing_longrun_lambda_history.csv"
REGIME_PROBS = ROOT / "regime_out" / "regime_probabilities.csv"
PORT_SUMMARY = ALPHA_DIR / "exact_holdings_rr_alpha_summary.csv"
PORT_MONTHLY = ALPHA_DIR / "exact_holdings_rr_alpha_monthly.csv"
TC_ROBUSTNESS = ALPHA_DIR / "transaction_cost_robustness.csv"
ALPHA_PRED = ALPHA_DIR / "pure_alpha_oos_predictions.csv"
ALPHA_DIAG = ALPHA_DIR / "pure_alpha_oos_diagnostics.csv"
PANEL_FILE = ROOT / "data_processed" / "sp500_panel_with_signals.csv"
FACTOR_WIDE = ROOT / "data_processed" / "sp500_factor_returns_wide.csv"

FACTOR_LABELS = {
    "earnings_yield": "Value",
    "gross_profitability": "Profitability",
    "investment": "Investment",
    "momentum": "Momentum",
}

STRATEGY_LABELS = {
    "bench_ret": "Benchmark",
    "port_ret_lt": "Static factor allocation",
    "port_ret_ft": "Dynamic factor allocation",
    "port_ret_ft_rr": "Regime-adjusted dynamic allocation",
    "port_ret_ft_rr_alpha": "Full strategy",
}


plt.rcParams.update({
    "figure.dpi": 140,
    "savefig.dpi": 300,
    "font.family": "serif",
    "font.size": 9,
    "axes.titlesize": 10,
    "axes.labelsize": 9,
    "legend.fontsize": 8,
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "grid.linewidth": 0.6,
})


def month_endize(s):
    return pd.to_datetime(s, errors="coerce").dt.to_period("M").dt.to_timestamp("M")


def pct(x, digits=2):
    if pd.isna(x):
        return ""
    return f"{100 * float(x):.{digits}f}"


def dec(x, digits=3):
    if pd.isna(x):
        return ""
    return f"{float(x):.{digits}f}"


def sci(x, digits=2):
    if pd.isna(x):
        return ""
    x = float(x)
    if x == 0:
        return "0"
    if 0.01 <= abs(x) < 1000:
        return f"{x:.{digits}f}"
    exp = int(np.floor(np.log10(abs(x))))
    coeff = x / (10 ** exp)
    return rf"\({coeff:.{digits}f}\times 10^{{{exp}}}\)"


def wealth_curve(ret):
    return (1.0 + pd.Series(ret).fillna(0.0)).cumprod()


def drawdown(ret):
    w = wealth_curve(ret)
    return w / w.cummax() - 1.0


def rolling_return_to_volatility(ret, window=60):
    r = pd.Series(ret, dtype=float)
    mu = r.rolling(window).mean()
    sd = r.rolling(window).std(ddof=0)
    return np.sqrt(12.0) * mu / sd


def rolling_ir(active_ret, window=60):
    r = pd.Series(active_ret, dtype=float)
    mu = r.rolling(window).mean()
    sd = r.rolling(window).std(ddof=0)
    return np.sqrt(12.0) * mu / sd


def perf_summary(ret):
    ret = pd.Series(ret).dropna()
    if ret.empty:
        return pd.Series(dtype=float)
    wealth = wealth_curve(ret)
    dd = wealth / wealth.cummax() - 1.0
    sd = ret.std(ddof=0)
    return pd.Series({
        "n_months": len(ret),
        "ann_return": wealth.iloc[-1] ** (12.0 / len(ret)) - 1.0,
        "ann_vol": sd * np.sqrt(12.0),
        "ret_to_vol": np.sqrt(12.0) * ret.mean() / sd if sd > 0 else np.nan,
        "max_drawdown": dd.min(),
        "hit_rate": (ret > 0).mean(),
    })


def active_perf_summary(port_ret, bench_ret):
    port_ret = pd.Series(port_ret, dtype=float).dropna()
    bench_ret = pd.Series(bench_ret, dtype=float).reindex(port_ret.index).dropna()
    port_ret = port_ret.reindex(bench_ret.index)
    if port_ret.empty:
        return pd.Series(dtype=float)
    active = port_ret - bench_ret
    wealth = wealth_curve(port_ret)
    sd = port_ret.std(ddof=0)
    active_sd = active.std(ddof=0)
    return pd.Series({
        "ann_return": wealth.iloc[-1] ** (12.0 / len(port_ret)) - 1.0,
        "ann_vol": sd * np.sqrt(12.0),
        "ret_to_vol": np.sqrt(12.0) * port_ret.mean() / sd if sd > 0 else np.nan,
        "tracking_error": active_sd * np.sqrt(12.0),
        "information_ratio": np.sqrt(12.0) * active.mean() / active_sd if active_sd > 0 else np.nan,
    })


def savefig(fig, stem):
    pdf = FIG_DIR / f"{stem}.pdf"
    png = FIG_DIR / f"{stem}.png"
    try:
        fig.tight_layout(pad=0.35)
    except Exception:
        pass
    fig.savefig(pdf, bbox_inches="tight")
    fig.savefig(png, bbox_inches="tight")
    plt.close(fig)
    return pdf, png


def set_plain_log_ticks(ax, values):
    values = pd.Series(values, dtype=float).replace([np.inf, -np.inf], np.nan).dropna()
    if values.empty:
        return
    min_val = values.min()
    lo = max(0.70, min_val * 0.90) if min_val < 1.0 else max(1.0, min_val * 0.95)
    hi = values.max() * 1.05
    candidates = np.array([0.8, 1, 2, 5, 10, 20, 50, 100], dtype=float)
    ticks = candidates[(candidates >= lo) & (candidates <= hi)]
    if len(ticks) < 3:
        ticks = candidates[(candidates >= lo) & (candidates <= hi)]
    ax.set_ylim(lo, hi)
    ax.yaxis.set_major_locator(FixedLocator(ticks))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{y:g}"))
    ax.yaxis.set_minor_formatter(NullFormatter())


def clean_summary():
    s = pd.read_csv(PORT_SUMMARY)
    s = s[s["strategy"].astype(str) != "---------"].copy()
    for c in s.columns:
        if c not in ["strategy", "budget"]:
            s[c] = pd.to_numeric(s[c], errors="coerce")
    return s.reset_index(drop=True)


def normalize_long_only_factor_weights(arr):
    arr = pd.to_numeric(pd.Series(arr), errors="coerce").fillna(0.0).to_numpy(dtype=float)
    arr = np.clip(arr, 0.0, None)
    s = arr.sum()
    if s <= 0:
        return np.repeat(1.0 / len(arr), len(arr))
    return arr / s


def normalize_long_only_stock_weights(w, fallback=None):
    w = np.asarray(w, dtype=float)
    w = np.clip(w, 0.0, None)
    s = w.sum()
    if s > 0:
        return w / s
    if fallback is not None:
        return np.asarray(fallback, dtype=float)
    return w


def xsec_winsorize(s, lower=0.01, upper=0.99):
    s = pd.to_numeric(pd.Series(s), errors="coerce")
    if s.notna().sum() < 10:
        return s
    lo, hi = s.quantile([lower, upper])
    return s.clip(lo, hi)


def xsec_zscore(s):
    s = pd.to_numeric(pd.Series(s), errors="coerce")
    sd = s.std(ddof=0)
    if pd.isna(sd) or sd == 0:
        return pd.Series(np.nan, index=s.index)
    return (s - s.mean()) / sd


def build_sign_preserving_adjustment(active_base, alpha_score, tail_q=0.90, min_names=3):
    active = pd.Series(active_base).astype(float).replace([np.inf, -np.inf], np.nan).fillna(0.0)
    score = pd.to_numeric(pd.Series(alpha_score, index=active.index), errors="coerce")
    adjustment = pd.Series(0.0, index=active.index, dtype=float)

    long_mask = active > 0
    long_score = score[long_mask].dropna()
    if len(long_score) >= min_names:
        q_hi = long_score.quantile(tail_q)
        pick_long = long_mask & (score >= q_hi)
        base_long = active[pick_long].clip(lower=0.0)
        if base_long.sum() > 0:
            adjustment.loc[pick_long] += 0.5 * base_long / base_long.sum()

    short_mask = active < 0
    short_score = score[short_mask].dropna()
    if len(short_score) >= min_names:
        q_lo = short_score.quantile(1.0 - tail_q)
        pick_short = short_mask & (score <= q_lo)
        base_short = (-active[pick_short]).clip(lower=0.0)
        if base_short.sum() > 0:
            adjustment.loc[pick_short] -= 0.5 * base_short / base_short.sum()

    adjustment = adjustment - adjustment.mean()
    denom = adjustment.abs().sum()
    if denom > 0:
        adjustment = adjustment / denom
    else:
        adjustment[:] = 0.0
    return adjustment.to_numpy(dtype=float)


def build_exact_factor_vector(month_df, signal_col, top_q=0.30, bottom_q=0.30):
    x = month_df[["permno", "bench_w", signal_col]].copy()
    x = x.dropna(subset=[signal_col, "bench_w"]).copy()
    x = x[x["bench_w"] > 0].copy()
    n = len(x)
    n_top = int(np.floor(n * top_q))
    n_bot = int(np.floor(n * bottom_q))
    vec = pd.Series(0.0, index=month_df.index)
    if n < 20 or n_top < 1 or n_bot < 1 or (n_top + n_bot >= n):
        return vec
    x = x.sort_values(signal_col, ascending=True)
    bottom = x.iloc[:n_bot].copy()
    top = x.iloc[-n_top:].copy()
    vec.loc[top.index] = (top["bench_w"] / top["bench_w"].sum()).values
    vec.loc[bottom.index] = -(bottom["bench_w"] / bottom["bench_w"].sum()).values
    return vec


def regime_shift_scalar(p_bear, band=0.10):
    if pd.isna(p_bear):
        return 0.0
    x = float(p_bear) - 0.5
    if abs(x) <= band:
        return 0.0
    scale = (abs(x) - band) / (0.5 - band)
    return np.sign(x) * max(0.0, min(1.0, scale))


def rebuild_monthly_portfolios():
    print("Rebuilding exact-holdings monthly portfolio returns...")
    oos = pd.read_csv(FACTOR_OOS, parse_dates=["realized_month"])
    regime = pd.read_csv(REGIME_PROBS, parse_dates=["realized_month"])
    alpha = pd.read_csv(ALPHA_PRED, parse_dates=["realized_month"])

    for df in [oos, regime, alpha]:
        df.columns = [c.strip().lower() for c in df.columns]
    oos["realized_month"] = month_endize(oos["realized_month"])
    regime["realized_month"] = month_endize(regime["realized_month"])
    alpha["realized_month"] = month_endize(alpha["realized_month"])

    need_oos = [
        "realized_month",
        "long_w_longrun_earnings_yield",
        "long_w_longrun_gross_profitability",
        "long_w_longrun_investment",
        "long_w_longrun_momentum",
        "long_w_earnings_yield",
        "long_w_gross_profitability",
        "long_w_investment",
        "long_w_momentum",
    ]
    wdf = oos[need_oos].copy().merge(
        regime[["realized_month", "p_bear_logit"]].rename(columns={"p_bear_logit": "p_bear_regime"}),
        on="realized_month",
        how="left",
    )
    wdf["p_bear_regime"] = pd.to_numeric(wdf["p_bear_regime"], errors="coerce").fillna(0.5)

    rr_direction = np.array([-1.0, 1.0, 1.0, -1.0], dtype=float)
    lt_rows, tm_rows, rr_rows = [], [], []
    for _, r in wdf.iterrows():
        lt = normalize_long_only_factor_weights([
            r["long_w_longrun_earnings_yield"],
            r["long_w_longrun_gross_profitability"],
            r["long_w_longrun_investment"],
            r["long_w_longrun_momentum"],
        ])
        tm = normalize_long_only_factor_weights([
            r["long_w_earnings_yield"],
            r["long_w_gross_profitability"],
            r["long_w_investment"],
            r["long_w_momentum"],
        ])
        z_reg = regime_shift_scalar(r["p_bear_regime"], band=0.10)
        rr = normalize_long_only_factor_weights(tm * np.exp(0.25 * z_reg * rr_direction))
        lt_rows.append(lt)
        tm_rows.append(tm)
        rr_rows.append(rr)

    lt_arr, tm_arr, rr_arr = np.vstack(lt_rows), np.vstack(tm_rows), np.vstack(rr_rows)
    for prefix, arr in [("lt", lt_arr), ("tm", tm_arr), ("tm_rr", rr_arr)]:
        wdf[f"w_value_{prefix}"] = arr[:, 0]
        wdf[f"w_prof_{prefix}"] = arr[:, 1]
        wdf[f"w_inv_{prefix}"] = arr[:, 2]
        wdf[f"w_mom_{prefix}"] = arr[:, 3]

    panel = pd.read_csv(PANEL_FILE, low_memory=False)
    panel.columns = [c.strip().lower() for c in panel.columns]
    panel["month_end"] = month_endize(panel["month_end"])
    for c in ["permno", "me", "ret", "next_ret", "ep_exi", "bm", "gprof", "inv_conservative", "investment_w", "investment_clean", "mom_12_1"]:
        if c in panel.columns:
            panel[c] = pd.to_numeric(panel[c], errors="coerce")
    panel = panel.dropna(subset=["permno", "month_end", "me", "next_ret"]).copy()
    panel = panel[panel["me"] > 0].copy()
    panel["permno"] = panel["permno"].astype(int)
    panel["value_signal"] = panel["ep_exi"].combine_first(panel["bm"])
    if "inv_conservative" not in panel.columns or panel["inv_conservative"].isna().all():
        if "investment_w" in panel.columns:
            panel["inv_conservative"] = -panel["investment_w"]
        else:
            panel["inv_conservative"] = -panel["investment_clean"]
    panel["bench_w"] = panel["me"] / panel.groupby("month_end")["me"].transform("sum")
    panel["realized_month"] = panel["month_end"] + pd.offsets.MonthEnd(1)
    panel = panel[[
        "month_end", "realized_month", "permno", "bench_w", "next_ret",
        "value_signal", "gprof", "inv_conservative", "mom_12_1",
    ]].copy()

    enh = panel.merge(wdf, on="realized_month", how="inner")
    enh = enh.dropna(subset=["next_ret"]).sort_values(["realized_month", "permno"]).reset_index(drop=True)

    signal_map = {
        "value": "value_signal",
        "prof": "gprof",
        "inv": "inv_conservative",
        "mom": "mom_12_1",
    }
    for fac in signal_map:
        enh[f"exact_{fac}_vec"] = 0.0
    for _, g in enh.groupby("month_end", sort=True):
        idx = g.index
        for fac, col in signal_map.items():
            enh.loc[idx, f"exact_{fac}_vec"] = build_exact_factor_vector(g, col).values

    for prefix in ["lt", "tm", "tm_rr"]:
        enh[f"active_vec_{prefix}_raw"] = (
            enh[f"w_value_{prefix}"] * enh["exact_value_vec"]
            + enh[f"w_prof_{prefix}"] * enh["exact_prof_vec"]
            + enh[f"w_inv_{prefix}"] * enh["exact_inv_vec"]
            + enh[f"w_mom_{prefix}"] * enh["exact_mom_vec"]
        )

    alpha["permno"] = pd.to_numeric(alpha["permno"], errors="coerce").astype("Int64")
    alpha = alpha.dropna(subset=["permno", "realized_month", "pred_alpha"]).copy()
    alpha["permno"] = alpha["permno"].astype(int)
    enh = enh.merge(alpha[["permno", "realized_month", "pred_alpha"]], on=["permno", "realized_month"], how="left")
    enh["pred_alpha_w"] = enh.groupby("realized_month")["pred_alpha"].transform(xsec_winsorize)
    enh["pred_alpha_z"] = enh.groupby("realized_month")["pred_alpha_w"].transform(xsec_zscore)
    enh["pred_alpha_z"] = enh["pred_alpha_z"].fillna(0.0).clip(-3.0, 3.0)

    rows = []
    budgets = [0.25, 0.30, 0.40, 0.50, 0.75, 1.00]
    for budget in budgets:
        prev = {k: None for k in ["lt", "ft", "rr", "rra"]}
        for dt, g in enh.groupby("realized_month", sort=True):
            g = g.copy().sort_values("permno")
            bench_w = g["bench_w"].to_numpy(float)
            ret_next = g["next_ret"].to_numpy(float)
            permnos = g["permno"].to_numpy()

            active_lt = g["active_vec_lt_raw"].to_numpy(float)
            active_ft = g["active_vec_tm_raw"].to_numpy(float)
            active_rr = g["active_vec_tm_rr_raw"].to_numpy(float)

            w_lt = normalize_long_only_stock_weights(bench_w + budget * active_lt, fallback=bench_w)
            w_ft = normalize_long_only_stock_weights(bench_w + budget * active_ft, fallback=bench_w)
            w_rr = normalize_long_only_stock_weights(bench_w + budget * active_rr, fallback=bench_w)
            residual_adjustment = build_sign_preserving_adjustment(active_rr, g["pred_alpha_z"], tail_q=0.90)
            w_rra = normalize_long_only_stock_weights(w_rr + 1.5 * budget * residual_adjustment, fallback=w_rr)
            bench_ret = float(np.dot(bench_w, ret_next))

            def calc_turnover(key, w_now, period_ret, port_ret):
                curr = pd.Series(w_now, index=permnos)
                old = prev[key]
                prev[key] = {
                    "weights": curr,
                    "returns": pd.Series(period_ret, index=permnos),
                    "port_ret": port_ret,
                }
                if old is None:
                    return np.nan
                old_w = old["weights"]
                old_r = old["returns"]
                old_port_ret = old["port_ret"]
                names = old_w.index.union(curr.index)
                drift = old_w.reindex(names, fill_value=0.0) * (1.0 + old_r.reindex(names, fill_value=0.0))
                denom = 1.0 + old_port_ret
                if denom != 0:
                    drift = drift / denom
                return 0.5 * np.abs(curr.reindex(names, fill_value=0.0) - drift).sum()

            rec = {
                "realized_month": dt,
                "budget": budget,
                "bench_ret": bench_ret,
            }
            for key, w, active in [
                ("lt", w_lt, active_lt),
                ("ft", w_ft, active_ft),
                ("ft_rr", w_rr, active_rr),
                ("ft_rr_alpha", w_rra, active_rr),
            ]:
                rec[f"port_ret_{key}"] = float(np.dot(w, ret_next))
                rec[f"active_ret_{key}"] = rec[f"port_ret_{key}"] - bench_ret
                rec[f"active_share_{key}"] = 0.5 * np.abs(w - bench_w).sum()
            rec["turnover_lt"] = calc_turnover("lt", w_lt, ret_next, rec["port_ret_lt"])
            rec["turnover_ft"] = calc_turnover("ft", w_ft, ret_next, rec["port_ret_ft"])
            rec["turnover_ft_rr"] = calc_turnover("rr", w_rr, ret_next, rec["port_ret_ft_rr"])
            rec["turnover_ft_rr_alpha"] = calc_turnover("rra", w_rra, ret_next, rec["port_ret_ft_rr_alpha"])
            rows.append(rec)

    monthly = pd.DataFrame(rows).sort_values(["budget", "realized_month"])
    monthly.to_csv(PORT_MONTHLY, index=False)
    print(f"Saved {PORT_MONTHLY.relative_to(ROOT)}")
    return monthly


def load_monthly_portfolios():
    if PORT_MONTHLY.exists():
        df = pd.read_csv(PORT_MONTHLY, parse_dates=["realized_month"])
        df["realized_month"] = month_endize(df["realized_month"])
        return df
    return rebuild_monthly_portfolios()


def make_portfolio_tables(summary):
    keep = summary[(summary["budget"].astype(str).isin(["bench"])) | (summary["budget"].astype(str) == "1.0") | (summary["budget"].astype(str) == "1")].copy()
    order = ["benchmark", "LT", "FT", "FT + RR", "FT + RR + Alpha"]
    label_map = {
        "benchmark": "Benchmark",
        "LT": "Static factor allocation",
        "FT": "Dynamic factor allocation",
        "FT + RR": "Regime-adjusted dynamic allocation",
        "FT + RR + Alpha": "Full strategy with residual-return adjustment",
    }
    keep["strategy_order"] = pd.Categorical(keep["strategy"], categories=order, ordered=True)
    keep["strategy_label"] = keep["strategy"].map(label_map)
    keep = keep.sort_values("strategy_order")

    lines = [
        r"\begin{tabular}{lrrrrrrrr}",
        r"\toprule",
        r"Strategy & Ann. ret. & Ann. vol. & Ret./vol. & Max DD & TE & IR & Turnover & Active share \\",
        r"\midrule",
    ]
    for _, r in keep.iterrows():
        lines.append(
            f"{r['strategy_label']} & {pct(r['ann_return'])} & {pct(r['ann_vol'])} & {dec(r['ret_to_vol'])} & "
            f"{pct(r['max_drawdown'])} & {pct(r['tracking_error'])} & {dec(r['information_ratio'])} & "
            f"{pct(r['avg_turnover'])} & {pct(r['avg_active_share'])} \\\\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "performance_budget_100.tex").write_text("\n".join(lines) + "\n")

    bench = summary[summary["strategy"].astype(str) == "benchmark"].iloc[0]
    budget_work = summary[summary["strategy"].astype(str).isin(["LT", "FT + RR + Alpha"])].copy()
    budget_work = budget_work[pd.to_numeric(budget_work["budget"], errors="coerce").notna()].copy()
    budget_work["budget_num"] = pd.to_numeric(budget_work["budget"], errors="coerce")
    budget_work["strategy_label"] = budget_work["strategy"].replace({
        "LT": "Static factor allocation",
        "FT + RR + Alpha": "Full strategy",
    })
    budget_work["strategy_label"] = pd.Categorical(
        budget_work["strategy_label"],
        categories=["Static factor allocation", "Full strategy"],
        ordered=True,
    )
    budget_work = budget_work.sort_values(["budget_num", "strategy_label"])
    lines = [
        r"\begin{tabular}{llrrrrrr}",
        r"\toprule",
        r"Budget & Strategy & Ann. ret. & Ret./vol. & TE & IR & Turnover & Active share \\",
        r"\midrule",
        f"-- & Benchmark & {pct(bench['ann_return'])} & {dec(bench['ret_to_vol'])} &  &  &  &  \\\\",
    ]
    last_budget = None
    for _, r in budget_work.iterrows():
        budget_txt = dec(r["budget_num"], 2) if last_budget != r["budget_num"] else ""
        last_budget = r["budget_num"]
        lines.append(
            f"{budget_txt} & {r['strategy_label']} & {pct(r['ann_return'])} & {dec(r['ret_to_vol'])} & "
            f"{pct(r['tracking_error'])} & {dec(r['information_ratio'])} & "
            f"{pct(r['avg_turnover'])} & {pct(r['avg_active_share'])} \\\\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "budget_sensitivity.tex").write_text("\n".join(lines) + "\n")


def make_incremental_stack_outputs(summary):
    bench = summary.loc[summary["strategy"].astype(str) == "benchmark", "ann_return"].iloc[0]
    strat_order = ["LT", "FT", "FT + RR", "FT + RR + Alpha"]
    full_label = "FT + RR + Alpha"
    work = summary[summary["strategy"].astype(str).isin(strat_order)].copy()
    work["budget_num"] = pd.to_numeric(work["budget"], errors="coerce")
    work = work.dropna(subset=["budget_num"]).copy()

    rows = []
    for budget, g in work.groupby("budget_num", sort=True):
        by_strategy = g.set_index("strategy")
        missing = [s for s in strat_order if s not in by_strategy.index]
        if missing:
            continue

        lt = float(by_strategy.loc["LT", "ann_return"])
        ft = float(by_strategy.loc["FT", "ann_return"])
        rr = float(by_strategy.loc["FT + RR", "ann_return"])
        full = float(by_strategy.loc[full_label, "ann_return"])
        rows.append({
            "budget": budget,
            "bench_return": bench,
            "lt_return": lt,
            "full_return": full,
            "lt_lift": lt - bench,
            "timing_lift": ft - lt,
            "regime_lift": rr - ft,
            "alpha_lift": full - rr,
            "full_lift": full - bench,
            "full_ret_to_vol": float(by_strategy.loc[full_label, "ret_to_vol"]),
            "full_ir": float(by_strategy.loc[full_label, "information_ratio"]),
            "full_te": float(by_strategy.loc[full_label, "tracking_error"]),
        })

    inc = pd.DataFrame(rows).sort_values("budget")
    lines = [
        r"\begin{tabular}{rrrrrrrrrrr}",
        r"\toprule",
        r"Budget & Bench ret. & Static ret. & Full ret. & Static lift & + Timing & + Regime & + Residual & Full lift & Full ret./vol. & Full IR \\",
        r"\midrule",
    ]
    for _, r in inc.iterrows():
        lines.append(
            f"{dec(r['budget'], 2)} & {pct(r['bench_return'])} & {pct(r['lt_return'])} & "
            f"{pct(r['full_return'])} & {pct(r['lt_lift'])} & {pct(r['timing_lift'])} & "
            f"{pct(r['regime_lift'])} & {pct(r['alpha_lift'])} & {pct(r['full_lift'])} & "
            f"{dec(r['full_ret_to_vol'])} & {dec(r['full_ir'])} \\\\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "incremental_stack_by_budget.tex").write_text("\n".join(lines) + "\n")

    fig, ax = plt.subplots(figsize=(7.1, 3.25))
    x = np.arange(len(inc))
    components = [
        ("lt_lift", "Static factor allocation", "#4C566A"),
        ("timing_lift", "Dynamic timing", "#5E81AC"),
        ("regime_lift", "Regime adjustment", "#A3BE8C"),
        ("alpha_lift", "Residual-return adjustment", "#BF616A"),
    ]
    bottom = np.zeros(len(inc))
    for col, label, color in components:
        vals = inc[col].to_numpy(float) * 100.0
        ax.bar(x, vals, bottom=bottom, width=0.68, label=label, color=color, edgecolor="white", linewidth=0.5)
        bottom = bottom + vals
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{b:.2f}" for b in inc["budget"]])
    ax.set_xlabel("Active-budget intensity")
    ax.set_ylabel("Annualized return lift vs. benchmark (pp)")
    ax.set_title("Incremental return contribution by strategy component")
    ax.legend(frameon=False, ncol=2, loc="upper left")
    savefig(fig, "strategy_stack_incremental_return")
    return inc


def make_transaction_cost_robustness(monthly, summary):
    """Apply one-way proportional transaction costs to the full model."""
    rows = []
    cost_grid_bps = [0, 10, 25, 50]
    for budget, g in monthly.groupby("budget", sort=True):
        g = g.sort_values("realized_month").copy()
        turnover = pd.to_numeric(g["turnover_ft_rr_alpha"], errors="coerce").fillna(0.0)
        bench = pd.to_numeric(g["bench_ret"], errors="coerce")
        gross = pd.to_numeric(g["port_ret_ft_rr_alpha"], errors="coerce")
        avg_turnover = turnover.replace(0.0, np.nan).mean()
        break_even_bps = (
            (gross - bench).mean() / avg_turnover * 10000.0
            if pd.notna(avg_turnover) and avg_turnover > 0
            else np.nan
        )

        rec = {
            "budget": float(budget),
            "avg_turnover": avg_turnover,
            "break_even_bps": break_even_bps,
            "gross_active_mean": (gross - bench).mean(),
        }
        for c_bps in cost_grid_bps:
            net_ret = gross - (c_bps / 10000.0) * turnover
            stats = active_perf_summary(net_ret, bench)
            rec[f"ann_return_{c_bps}bps"] = stats["ann_return"]
            rec[f"ret_to_vol_{c_bps}bps"] = stats["ret_to_vol"]
            rec[f"tracking_error_{c_bps}bps"] = stats["tracking_error"]
            rec[f"information_ratio_{c_bps}bps"] = stats["information_ratio"]
        rows.append(rec)

    rob = pd.DataFrame(rows).sort_values("budget")
    rob.to_csv(TC_ROBUSTNESS, index=False)

    display = rob.copy()
    gross_summary = summary[summary["strategy"].astype(str) == "FT + RR + Alpha"].copy()
    gross_summary["budget_num"] = pd.to_numeric(gross_summary["budget"], errors="coerce")
    gross_summary = gross_summary.dropna(subset=["budget_num"]).set_index("budget_num")
    for idx, r in display.iterrows():
        budget = float(r["budget"])
        if budget not in gross_summary.index:
            continue
        s = gross_summary.loc[budget]
        display.loc[idx, "avg_turnover"] = s["avg_turnover"]
        display.loc[idx, "ann_return_0bps"] = s["ann_return"]
        display.loc[idx, "ret_to_vol_0bps"] = s["ret_to_vol"]
        display.loc[idx, "tracking_error_0bps"] = s["tracking_error"]
        display.loc[idx, "information_ratio_0bps"] = s["information_ratio"]
        if pd.notna(s["avg_turnover"]) and s["avg_turnover"] > 0:
            display.loc[idx, "break_even_bps"] = r["gross_active_mean"] / s["avg_turnover"] * 10000.0

    lines = [
        r"\begin{tabular}{lrrrrrrrrrrr}",
        r"\toprule",
        r"Budget & Turnover & Break-even bps & Gross ret. & Gross ret./vol. & Net ret. 10 bps & Net ret./vol. 10 bps & Net ret. 25 bps & Net ret./vol. 25 bps & Net ret. 50 bps & Net ret./vol. 50 bps & Net IR 50 bps \\",
        r"\midrule",
    ]
    for _, r in display.iterrows():
        lines.append(
            f"{dec(r['budget'], 2)} & {pct(r['avg_turnover'])} & {dec(r['break_even_bps'], 1)} & "
            f"{pct(r['ann_return_0bps'])} & {dec(r['ret_to_vol_0bps'])} & "
            f"{pct(r['ann_return_10bps'])} & {dec(r['ret_to_vol_10bps'])} & "
            f"{pct(r['ann_return_25bps'])} & {dec(r['ret_to_vol_25bps'])} & "
            f"{pct(r['ann_return_50bps'])} & {dec(r['ret_to_vol_50bps'])} & "
            f"{dec(r['information_ratio_50bps'])} \\\\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "transaction_cost_robustness.tex").write_text("\n".join(lines) + "\n")

    lines = [
        r"\begin{tabular}{lrrrrrr}",
        r"\toprule",
        r"Budget & Turnover & Break-even bps & Gross ret. & Net ret. 10 bps & Net ret. 25 bps & Net ret. 50 bps \\",
        r"\midrule",
    ]
    for _, r in display.iterrows():
        lines.append(
            f"{dec(r['budget'], 2)} & {pct(r['avg_turnover'])} & {dec(r['break_even_bps'], 1)} & "
            f"{pct(r['ann_return_0bps'])} & {pct(r['ann_return_10bps'])} & "
            f"{pct(r['ann_return_25bps'])} & {pct(r['ann_return_50bps'])} \\\\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "transaction_cost_returns.tex").write_text("\n".join(lines) + "\n")

    lines = [
        r"\begin{tabular}{lrrrrr}",
        r"\toprule",
        r"Budget & Gross ret./vol. & Net ret./vol. 10 bps & Net ret./vol. 25 bps & Net ret./vol. 50 bps & Net IR 50 bps \\",
        r"\midrule",
    ]
    for _, r in display.iterrows():
        lines.append(
            f"{dec(r['budget'], 2)} & {dec(r['ret_to_vol_0bps'])} & {dec(r['ret_to_vol_10bps'])} & "
            f"{dec(r['ret_to_vol_25bps'])} & {dec(r['ret_to_vol_50bps'])} & "
            f"{dec(r['information_ratio_50bps'])} \\\\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "transaction_cost_risk.tex").write_text("\n".join(lines) + "\n")
    return rob


def make_factor_timing_figures():
    oos = pd.read_csv(FACTOR_OOS, parse_dates=["realized_month"])
    lam = pd.read_csv(LAMBDA_HISTORY, parse_dates=["test_start"])
    ic = pd.read_csv(FACTOR_IC, parse_dates=["realized_month"])
    oos["realized_month"] = month_endize(oos["realized_month"])
    lam["test_start"] = month_endize(lam["test_start"])
    ic["realized_month"] = month_endize(ic["realized_month"])

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.1, 3.55), sharex=True, height_ratios=[3.0, 0.85])
    for f, label in FACTOR_LABELS.items():
        ax1.plot(oos["realized_month"], oos[f"long_w_{f}"], lw=1.5, label=label)
    ax1.set_ylabel("Long-only factor weight")
    ax1.set_ylim(-0.02, 1.02)
    ax1.legend(ncol=4, frameon=False, loc="upper center")
    ax1.set_title("Dynamic factor-timing weights")
    ax2.plot(lam["test_start"], lam["best_lambda_long_lr"], color="black", lw=1.2)
    ax2.set_yscale("log")
    ax2.set_ylim(1e-3, 1.2e5)
    ax2.yaxis.set_major_locator(FixedLocator([1e-3, 1e-2, 1, 1e2, 1e4, 1e5]))
    ax2.yaxis.set_major_formatter(FuncFormatter(lambda y, _: rf"$10^{{{int(np.log10(y))}}}$"))
    ax2.yaxis.set_minor_formatter(NullFormatter())
    ax2.set_ylabel(r"$\lambda$")
    ax2.set_xlabel("Realized month")
    savefig(fig, "factor_timing_weights_lambda")

    summary_rows = []
    for f, label in FACTOR_LABELS.items():
        vals = pd.to_numeric(oos[f"long_w_{f}"], errors="coerce").dropna()
        summary_rows.append((f"{label} weight", pct(vals.mean()), pct(vals.std(ddof=1)), pct(vals.min()), pct(vals.max())))
    vals = pd.to_numeric(lam["best_lambda_long_lr"], errors="coerce").dropna()
    summary_rows.append((r"Selected \(\lambda_t^*\)", sci(vals.mean()), sci(vals.std(ddof=1)), sci(vals.min()), sci(vals.max())))
    lines = [
        r"\begin{tabular}{lrrrr}",
        r"\toprule",
        r"Object & Mean & Std. dev. & Min & Max \\",
        r"\midrule",
    ]
    for row in summary_rows:
        lines.append(f"{row[0]} & {row[1]} & {row[2]} & {row[3]} & {row[4]} \\\\")
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "factor_timing_summary.tex").write_text("\n".join(lines) + "\n")

    fig, ax = plt.subplots(figsize=(7.1, 2.60))
    ax.plot(ic["realized_month"], ic["pearson_ic_longrun"].cumsum(), label="Long-run Pearson", lw=1.4)
    ax.plot(ic["realized_month"], ic["pearson_ic_timing"].cumsum(), label="Timing Pearson", lw=1.4)
    ax.plot(ic["realized_month"], ic["spearman_ic_timing"].cumsum(), label="Timing Spearman", lw=1.4, ls="--")
    ax.axhline(0, color="black", lw=0.8)
    ax.set_title("Cumulative factor information coefficients")
    ax.set_ylabel("Cumulative IC")
    ax.legend(frameon=False, ncol=3)
    savefig(fig, "factor_ic_cumulative")

    return oos, ic


def make_regime_outputs():
    reg = pd.read_csv(REGIME_PROBS, parse_dates=["realized_month"])
    reg["realized_month"] = month_endize(reg["realized_month"])
    for c in ["p_bear_logit", "y_true", "y_pred_logit"]:
        reg[c] = pd.to_numeric(reg[c], errors="coerce")

    valid = reg.dropna(subset=["p_bear_logit", "y_true", "y_pred_logit"]).copy()
    y = valid["y_true"].astype(int)
    pred = valid["y_pred_logit"].astype(int)
    p = valid["p_bear_logit"].astype(float)
    tp = int(((y == 1) & (pred == 1)).sum())
    tn = int(((y == 0) & (pred == 0)).sum())
    fp = int(((y == 0) & (pred == 1)).sum())
    fn = int(((y == 1) & (pred == 0)).sum())
    accuracy = (tp + tn) / len(valid)
    precision = tp / (tp + fp) if (tp + fp) else np.nan
    recall = tp / (tp + fn) if (tp + fn) else np.nan
    specificity = tn / (tn + fp) if (tn + fp) else np.nan
    try:
        from sklearn.metrics import roc_auc_score
        auc = roc_auc_score(y, p)
    except Exception:
        auc = np.nan

    lines = [
        r"\begin{tabular}{lrrrrrr}",
        r"\toprule",
        r"Accuracy & Precision & Recall & Specificity & AUC & True bear months & Test months \\",
        r"\midrule",
        f"{pct(accuracy)} & {pct(precision)} & {pct(recall)} & {pct(specificity)} & {dec(auc)} & {int(y.sum())} & {len(valid)} \\\\",
        r"\bottomrule",
        r"\end{tabular}",
    ]
    (TAB_DIR / "regime_metrics.tex").write_text("\n".join(lines) + "\n")

    fig, ax = plt.subplots(figsize=(7.1, 3.0))
    ax.fill_between(reg["realized_month"], 0, 1, where=reg["y_true"].astype(bool), color="0.85", step="mid", label="Realized bear state")
    ax.plot(reg["realized_month"], reg["p_bear_logit"], color="black", lw=1.2, label="Estimated bear probability")
    ax.axhline(0.5, color="0.2", lw=0.8, ls="--")
    ax.set_ylim(0, 1)
    ax.set_ylabel("Probability")
    ax.set_title("Out-of-sample regime probabilities")
    ax.legend(frameon=False, loc="upper left")
    savefig(fig, "regime_probability")

    oos = pd.read_csv(FACTOR_OOS, parse_dates=["realized_month"])
    oos["realized_month"] = month_endize(oos["realized_month"])
    wdf = oos[[
        "realized_month",
        "long_w_earnings_yield",
        "long_w_gross_profitability",
        "long_w_investment",
        "long_w_momentum",
    ]].merge(reg[["realized_month", "p_bear_logit"]], on="realized_month", how="inner")
    rr_direction = np.array([-1.0, 1.0, 1.0, -1.0], dtype=float)
    rr_rows = []
    for _, r in wdf.iterrows():
        tm = normalize_long_only_factor_weights([
            r["long_w_earnings_yield"],
            r["long_w_gross_profitability"],
            r["long_w_investment"],
            r["long_w_momentum"],
        ])
        z_reg = regime_shift_scalar(r["p_bear_logit"], band=0.10)
        rr = normalize_long_only_factor_weights(tm * np.exp(0.25 * z_reg * rr_direction))
        rr_rows.append(rr)
    rr_arr = np.vstack(rr_rows)
    wdf["value"] = rr_arr[:, 0]
    wdf["profitability"] = rr_arr[:, 1]
    wdf["investment"] = rr_arr[:, 2]
    wdf["momentum"] = rr_arr[:, 3]
    wdf["bucket"] = pd.cut(
        wdf["p_bear_logit"],
        [-np.inf, 0.40, 0.60, np.inf],
        labels=[r"Low \(p_t<0.40\)", r"Neutral \(0.40\le p_t\le0.60\)", r"High \(p_t>0.60\)"],
    )
    state = wdf.groupby("bucket", observed=False)[["value", "profitability", "investment", "momentum"]].mean()
    counts = wdf.groupby("bucket", observed=False).size()
    lines = [
        r"\begin{tabular}{lrrrrr}",
        r"\toprule",
        r"Bear-probability state & Months & Value & Profitability & Investment & Momentum \\",
        r"\midrule",
    ]
    for bucket, row in state.iterrows():
        lines.append(
            f"{bucket} & {int(counts.loc[bucket])} & {pct(row['value'])} & {pct(row['profitability'])} & "
            f"{pct(row['investment'])} & {pct(row['momentum'])} \\\\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "regime_conditional_weights.tex").write_text("\n".join(lines) + "\n")
    return reg, {"accuracy": accuracy, "precision": precision, "recall": recall, "specificity": specificity, "auc": auc}


def rebuild_alpha_diagnostics():
    print("Rebuilding alpha diagnostics from saved predictions and residual targets...")
    pred = pd.read_csv(ALPHA_PRED, parse_dates=["realized_month"])
    pred.columns = [c.strip().lower() for c in pred.columns]
    pred["realized_month"] = month_endize(pred["realized_month"])
    pred["permno"] = pd.to_numeric(pred["permno"], errors="coerce").astype("Int64")
    pred = pred.dropna(subset=["permno", "realized_month", "pred_alpha"]).copy()
    pred["permno"] = pred["permno"].astype(int)

    panel = pd.read_csv(PANEL_FILE, low_memory=False)
    panel.columns = [c.strip().lower() for c in panel.columns]
    panel["month_end"] = month_endize(panel["month_end"])
    for c in ["permno", "ret", "next_ret"]:
        panel[c] = pd.to_numeric(panel[c], errors="coerce")
    panel = panel.dropna(subset=["permno", "month_end", "ret", "next_ret"]).copy()
    panel["permno"] = panel["permno"].astype(int)
    panel["realized_month"] = panel["month_end"] + pd.offsets.MonthEnd(1)

    fac_raw = pd.read_csv(FACTOR_WIDE, low_memory=False)
    fac_raw.columns = [c.strip().lower() for c in fac_raw.columns]
    fac = fac_raw.rename(columns={
        "sp500_bench_ret": "mkt_excess",
        "earnings_yield": "val",
        "gross_profitability": "prof",
        "investment": "inv",
        "momentum": "mom",
    }).copy()
    fac["realized_month"] = month_endize(fac["realized_month"])
    for c in ["mkt_excess", "val", "prof", "inv", "mom"]:
        fac[c] = pd.to_numeric(fac[c], errors="coerce")
    fac["month_end"] = fac["realized_month"]
    fac = fac[["month_end", "mkt_excess", "val", "prof", "inv", "mom"]].dropna().sort_values("month_end")
    fac["realized_month"] = fac["month_end"] + pd.offsets.MonthEnd(1)
    fac_cur = fac[["month_end", "mkt_excess", "val", "prof", "inv", "mom"]].copy()
    fac_next = fac[["realized_month", "mkt_excess", "val", "prof", "inv", "mom"]].rename(columns={
        "mkt_excess": "mkt_excess_next",
        "val": "val_next",
        "prof": "prof_next",
        "inv": "inv_next",
        "mom": "mom_next",
    })

    hist = panel[["permno", "month_end", "ret", "realized_month", "next_ret"]].merge(fac_cur, on="month_end", how="left")
    hist = hist.sort_values(["permno", "month_end"])
    xcols = ["mkt_excess", "val", "prof", "inv", "mom"]
    beta_rows = []
    for permno, g in hist.groupby("permno", sort=False):
        g = g.reset_index(drop=True)
        for i in range(len(g)):
            sub = g.iloc[max(0, i - 60 + 1):i + 1].dropna(subset=["ret"] + xcols)
            if len(sub) < 36:
                continue
            try:
                beta = np.linalg.lstsq(sub[xcols].to_numpy(float), sub["ret"].to_numpy(float), rcond=None)[0]
            except Exception:
                continue
            beta_rows.append({
                "permno": permno,
                "month_end": g.loc[i, "month_end"],
                "realized_month": g.loc[i, "realized_month"],
                "beta_mkt": beta[0],
                "beta_val": beta[1],
                "beta_prof": beta[2],
                "beta_inv": beta[3],
                "beta_mom": beta[4],
            })
    betas = pd.DataFrame(beta_rows)
    model = (
        panel[["permno", "month_end", "realized_month", "next_ret"]]
        .merge(betas, on=["permno", "month_end", "realized_month"], how="inner")
        .merge(fac_next, on="realized_month", how="left")
    )
    model["resid_next_raw"] = (
        model["next_ret"]
        - model["beta_mkt"] * model["mkt_excess_next"]
        - model["beta_val"] * model["val_next"]
        - model["beta_prof"] * model["prof_next"]
        - model["beta_inv"] * model["inv_next"]
        - model["beta_mom"] * model["mom_next"]
    )
    model["resid_next_w"] = model.groupby("realized_month")["resid_next_raw"].transform(xsec_winsorize)
    model["resid_next_z"] = model.groupby("realized_month")["resid_next_w"].transform(xsec_zscore)
    diag = pred.merge(model[["permno", "realized_month", "resid_next_raw", "resid_next_z"]], on=["permno", "realized_month"], how="inner")
    diag.to_csv(ALPHA_DIAG, index=False)
    print(f"Saved {ALPHA_DIAG.relative_to(ROOT)}")
    return diag


def load_alpha_diagnostics():
    if ALPHA_DIAG.exists():
        diag = pd.read_csv(ALPHA_DIAG, parse_dates=["realized_month"])
        diag["realized_month"] = month_endize(diag["realized_month"])
        return diag
    return rebuild_alpha_diagnostics()


def make_alpha_outputs():
    diag = load_alpha_diagnostics()
    ic_rows = []
    quintile_rows = []
    for dt, g in diag.groupby("realized_month", sort=True):
        g = g.dropna(subset=["pred_alpha", "resid_next_raw", "resid_next_z"]).copy()
        if len(g) < 50:
            continue
        q80 = g["pred_alpha"].quantile(0.80)
        q20 = g["pred_alpha"].quantile(0.20)
        spread = g.loc[g["pred_alpha"] >= q80, "resid_next_raw"].mean() - g.loc[g["pred_alpha"] <= q20, "resid_next_raw"].mean()
        ic_rows.append({
            "realized_month": dt,
            "n_stocks": len(g),
            "pearson_ic": g["pred_alpha"].corr(g["resid_next_z"], method="pearson"),
            "spearman_ic": g["pred_alpha"].corr(g["resid_next_z"], method="spearman"),
            "top_bottom_resid_spread": spread,
        })
        try:
            q = pd.qcut(g["pred_alpha"].rank(method="first"), 5, labels=["Q1", "Q2", "Q3", "Q4", "Q5"])
        except ValueError:
            continue
        means = g.groupby(q, observed=False)["resid_next_z"].mean()
        rec = {"realized_month": dt}
        for label in ["Q1", "Q2", "Q3", "Q4", "Q5"]:
            rec[label] = means.get(label, np.nan)
        rec["Q5-Q1"] = rec["Q5"] - rec["Q1"]
        quintile_rows.append(rec)
    ic = pd.DataFrame(ic_rows).sort_values("realized_month")
    ic.to_csv(ALPHA_DIR / "pure_alpha_ic_diagnostics.csv", index=False)

    rows = []
    for col, label in [
        ("pearson_ic", "Pearson IC"),
        ("spearman_ic", "Spearman IC"),
        ("top_bottom_resid_spread", "Top-bottom residual spread"),
    ]:
        mu = ic[col].mean()
        sd = ic[col].std(ddof=0)
        rows.append({
            "metric": label,
            "mean": mu,
            "std": sd,
            "annualized_ratio": np.sqrt(12.0) * mu / sd if sd > 0 else np.nan,
            "positive_rate": (ic[col] > 0).mean(),
        })
    summary = pd.DataFrame(rows)
    lines = [
        r"\begin{tabular}{lrrrr}",
        r"\toprule",
        r"Metric & Mean & Std. dev. & Ann. ratio & Positive months \\",
        r"\midrule",
    ]
    for _, r in summary.iterrows():
        if "spread" in r["metric"].lower():
            mean_txt = pct(r["mean"])
            sd_txt = pct(r["std"])
        else:
            mean_txt = dec(r["mean"], 4)
            sd_txt = dec(r["std"], 4)
        lines.append(f"{r['metric']} & {mean_txt} & {sd_txt} & {dec(r['annualized_ratio'])} & {pct(r['positive_rate'])} \\\\")
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "alpha_ic.tex").write_text("\n".join(lines) + "\n")

    quint = pd.DataFrame(quintile_rows).sort_values("realized_month")
    qmean = quint[["Q1", "Q2", "Q3", "Q4", "Q5", "Q5-Q1"]].mean()
    lines = [
        r"\begin{tabular}{lr}",
        r"\toprule",
        r"Predicted residual-return portfolio & Mean realized standardized residual return \\",
        r"\midrule",
    ]
    for label in ["Q1", "Q2", "Q3", "Q4", "Q5"]:
        lines.append(f"{label} & {dec(qmean[label], 3)} \\\\")
    lines.extend([
        r"\midrule",
        f"Q5--Q1 & {dec(qmean['Q5-Q1'], 3)} \\\\",
        r"\bottomrule",
        r"\end{tabular}",
    ])
    (TAB_DIR / "alpha_quintile_monotonicity.tex").write_text("\n".join(lines) + "\n")

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.1, 4.15), sharex=True)
    ax1.plot(ic["realized_month"], ic["pearson_ic"].cumsum(), label="Pearson IC", lw=1.4)
    ax1.plot(ic["realized_month"], ic["spearman_ic"].cumsum(), label="Spearman IC", lw=1.4)
    ax1.axhline(0, color="black", lw=0.8)
    ax1.set_title("Residual-return forecast diagnostics")
    ax1.set_ylabel("Cumulative IC")
    ax1.legend(frameon=False, ncol=2)
    ax2.plot(ic["realized_month"], wealth_curve(ic["top_bottom_resid_spread"]), color="black", lw=1.4)
    ax2.axhline(1.0, color="black", lw=0.8, ls="--")
    ax2.set_ylabel("Spread wealth")
    ax2.set_xlabel("Realized month")
    savefig(fig, "alpha_ic_residual_spread")
    return ic


def make_portfolio_figures(monthly, summary):
    sub = monthly[monthly["budget"].round(2) == 1.00].sort_values("realized_month").copy()
    fig, ax = plt.subplots(figsize=(7.1, 3.2))
    wealth_paths = []
    for col, label in STRATEGY_LABELS.items():
        wealth = wealth_curve(sub[col])
        wealth_paths.append(wealth)
        ax.plot(sub["realized_month"], wealth, label=label, lw=1.4 if col != "bench_ret" else 1.8)
    ax.set_yscale("log")
    set_plain_log_ticks(ax, pd.concat(wealth_paths, ignore_index=True))
    ax.set_title("Cumulative wealth by strategy, active budget 1.00")
    ax.set_ylabel("Cumulative wealth, log scale")
    ax.legend(frameon=False, ncol=2)
    savefig(fig, "portfolio_cumulative_wealth")

    fig, ax = plt.subplots(figsize=(7.1, 3.05))
    for col, label in [
        ("active_ret_lt", "Static factor allocation"),
        ("active_ret_ft", "Dynamic factor allocation"),
        ("active_ret_ft_rr", "Regime-adjusted dynamic allocation"),
        ("active_ret_ft_rr_alpha", "Full strategy"),
    ]:
        ax.plot(sub["realized_month"], wealth_curve(sub[col]), label=label, lw=1.4)
    ax.axhline(1.0, color="black", lw=0.8, ls="--")
    ax.set_title("Cumulative active return relative to S&P 500 benchmark, active budget 1.00")
    ax.set_ylabel("Cumulative active return wealth")
    ax.legend(frameon=False, ncol=2)
    savefig(fig, "portfolio_cumulative_active_wealth")

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.1, 4.15), sharex=True)
    ax1.plot(sub["realized_month"], rolling_return_to_volatility(sub["bench_ret"]), label="Benchmark", lw=1.3)
    ax1.plot(sub["realized_month"], rolling_return_to_volatility(sub["port_ret_ft_rr_alpha"]), label="Full strategy", lw=1.3)
    ax1.axhline(0, color="black", lw=0.8)
    ax1.set_title("Five-year rolling return-to-volatility and active information ratio")
    ax1.set_ylabel("Rolling return-to-volatility")
    ax1.legend(frameon=False)
    ax2.plot(sub["realized_month"], rolling_ir(sub["active_ret_ft_rr_alpha"]), color="black", lw=1.3)
    ax2.axhline(0, color="black", lw=0.8)
    ax2.set_ylabel("Rolling active IR")
    ax2.set_xlabel("Realized month")
    savefig(fig, "rolling_ret_to_vol_ir")

    fig, ax1 = plt.subplots(figsize=(7.1, 3.15))
    full = summary[summary["strategy"] == "FT + RR + Alpha"].copy()
    full["budget_num"] = pd.to_numeric(full["budget"], errors="coerce")
    full = full.dropna(subset=["budget_num"]).sort_values("budget_num")
    ax1.plot(full["budget_num"], full["ret_to_vol"], marker="o", label="Ret./vol.", lw=1.4)
    ax1.plot(full["budget_num"], full["information_ratio"], marker="s", label="Information ratio", lw=1.4)
    ax1.set_xlabel("Active budget")
    ax1.set_ylabel("Ratio")
    ax2 = ax1.twinx()
    ax2.plot(full["budget_num"], full["tracking_error"] * 100, marker="^", color="0.35", label="Tracking error", lw=1.2)
    ax2.set_ylabel("Tracking error (%)")
    lines, labels = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines + lines2, labels + labels2, frameon=False, loc="upper left")
    ax1.set_title("Performance and tracking-error tradeoff")
    savefig(fig, "budget_tradeoff")


def newey_west_tstat(x, lag=3):
    x = pd.Series(x, dtype=float).dropna()
    if len(x) <= lag + 1:
        return np.nan
    e = x - x.mean()
    t = len(e)
    lrv = float(np.dot(e, e) / t)
    for ell in range(1, lag + 1):
        gamma = float(np.dot(e.iloc[ell:], e.iloc[:-ell]) / t)
        lrv += 2.0 * (1.0 - ell / (lag + 1.0)) * gamma
    if lrv <= 0:
        return np.nan
    se_mean = np.sqrt(lrv / t)
    return float(x.mean() / se_mean) if se_mean > 0 else np.nan


def make_active_return_inference_table(monthly, lag=3):
    """Newey-West inference for realized monthly active-return increments."""
    sub = monthly[monthly["budget"].round(2) == 1.00].sort_values("realized_month").copy()
    tests = [
        ("Static factor allocation minus benchmark", sub["active_ret_lt"]),
        ("Dynamic factor allocation minus static", sub["port_ret_ft"] - sub["port_ret_lt"]),
        ("Regime adjustment minus dynamic", sub["port_ret_ft_rr"] - sub["port_ret_ft"]),
        ("Residual-return adjustment minus regime-adjusted", sub["port_ret_ft_rr_alpha"] - sub["port_ret_ft_rr"]),
        ("Full strategy minus benchmark", sub["active_ret_ft_rr_alpha"]),
    ]
    lines = [
        r"\begin{tabular}{lrrr}",
        r"\toprule",
        r"Return spread & Mean monthly (\%) & Annualized mean (\%) & NW \(t\)-stat. \\",
        r"\midrule",
    ]
    for label, series in tests:
        x = pd.Series(series, dtype=float).dropna()
        lines.append(
            f"{label} & {pct(x.mean())} & {pct(12.0 * x.mean())} & "
            f"{dec(newey_west_tstat(x, lag=lag))} \\\\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "active_return_inference.tex").write_text("\n".join(lines) + "\n")


def make_crisis_period_table(monthly):
    """Summarize pre-specified stress windows using existing monthly outputs."""
    sub = monthly[monthly["budget"].round(2) == 1.00].sort_values("realized_month").copy()
    reg = pd.read_csv(REGIME_PROBS, parse_dates=["realized_month"])
    reg["realized_month"] = month_endize(reg["realized_month"])
    oos = pd.read_csv(FACTOR_OOS, parse_dates=["realized_month"])
    oos["realized_month"] = month_endize(oos["realized_month"])
    wdf = oos[[
        "realized_month",
        "long_w_earnings_yield",
        "long_w_gross_profitability",
        "long_w_investment",
        "long_w_momentum",
    ]].merge(reg[["realized_month", "p_bear_logit"]], on="realized_month", how="left")

    rr_direction = np.array([-1.0, 1.0, 1.0, -1.0], dtype=float)
    rr_rows = []
    for _, r in wdf.iterrows():
        tm = normalize_long_only_factor_weights([
            r["long_w_earnings_yield"],
            r["long_w_gross_profitability"],
            r["long_w_investment"],
            r["long_w_momentum"],
        ])
        z_reg = regime_shift_scalar(r["p_bear_logit"], band=0.10)
        rr_rows.append(normalize_long_only_factor_weights(tm * np.exp(0.25 * z_reg * rr_direction)))
    rr = np.vstack(rr_rows)
    wdf["rr_value"] = rr[:, 0]
    wdf["rr_profitability"] = rr[:, 1]
    wdf["rr_investment"] = rr[:, 2]
    wdf["rr_momentum"] = rr[:, 3]

    data = sub.merge(
        wdf[["realized_month", "p_bear_logit", "rr_value", "rr_profitability", "rr_investment", "rr_momentum"]],
        on="realized_month",
        how="left",
    )
    episodes = [
        ("Dot-com / early 2000s", "2000-04-30", "2002-09-30"),
        ("Global financial crisis", "2007-11-30", "2009-02-28"),
        ("Covid crash", "2020-02-29", "2020-03-31"),
        ("2022 tightening", "2022-01-31", "2022-10-31"),
    ]
    lines = [
        r"\begin{tabular}{lrrrrrrrrrrr}",
        r"\toprule",
        r"Episode & Months & Bench ret. & Full ret. & Active ret. & Avg. \(p_t\) & Value & Prof. & Inv. & Mom. & Bench DD & Full DD \\",
        r"\midrule",
    ]
    for label, start, end in episodes:
        g = data[(data["realized_month"] >= pd.Timestamp(start)) & (data["realized_month"] <= pd.Timestamp(end))].copy()
        if g.empty:
            continue
        bench_ret = wealth_curve(g["bench_ret"]).iloc[-1] - 1.0
        full_ret = wealth_curve(g["port_ret_ft_rr_alpha"]).iloc[-1] - 1.0
        bench_dd = drawdown(g["bench_ret"]).min()
        full_dd = drawdown(g["port_ret_ft_rr_alpha"]).min()
        lines.append(
            f"{label} & {len(g)} & {pct(bench_ret)} & {pct(full_ret)} & {pct(full_ret - bench_ret)} & "
            f"{pct(g['p_bear_logit'].mean())} & {pct(g['rr_value'].mean())} & "
            f"{pct(g['rr_profitability'].mean())} & {pct(g['rr_investment'].mean())} & "
            f"{pct(g['rr_momentum'].mean())} & {pct(bench_dd)} & {pct(full_dd)} \\\\"
        )
    lines.extend([r"\bottomrule", r"\end{tabular}"])
    (TAB_DIR / "crisis_period_performance.tex").write_text("\n".join(lines) + "\n")


def main():
    summary = clean_summary()
    monthly = load_monthly_portfolios()
    make_portfolio_tables(summary)
    make_incremental_stack_outputs(summary)
    make_transaction_cost_robustness(monthly, summary)
    make_factor_timing_figures()
    make_regime_outputs()
    make_alpha_outputs()
    make_portfolio_figures(monthly, summary)
    make_active_return_inference_table(monthly)
    make_crisis_period_table(monthly)
    print("Saved paper exhibits to:")
    print(f" - {FIG_DIR.relative_to(ROOT)}")
    print(f" - {TAB_DIR.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
