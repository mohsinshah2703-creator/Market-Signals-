"""Simple backtest of the technical score. Fundamentals and news history are not available
from free sources, so only the technical part can be tested honestly."""
import numpy as np
import pandas as pd
from signals import add_indicators, technical_score_series


def _metrics(r):
    r = r.dropna()
    if len(r) < 30:
        return None
    eq = (1 + r).cumprod()
    years = len(r) / 252
    cagr = eq.iloc[-1] ** (1 / years) - 1 if eq.iloc[-1] > 0 else -1.0
    dd = (eq / eq.cummax() - 1).min()
    sharpe = r.mean() / r.std() * np.sqrt(252) if r.std() > 0 else 0.0
    return {"Total return %": round((eq.iloc[-1] - 1) * 100, 1), "Yearly return %": round(cagr * 100, 1),
            "Worst drop %": round(dd * 100, 1), "Sharpe": round(sharpe, 2)}


def run_backtest(hist, buy_at=60, exit_below=50, cost_bps=10):
    """Buy when score >= buy_at, sell when it falls below exit_below. Trades happen the day after the signal."""
    score = technical_score_series(add_indicators(hist))
    start = score.first_valid_index()
    if start is None:
        raise ValueError("Not enough history to backtest (need 200+ trading days of data).")
    state, pos = 0, []
    for s in score:
        if np.isnan(s):
            state = 0
        elif state == 0 and s >= buy_at:
            state = 1
        elif state == 1 and s < exit_below:
            state = 0
        pos.append(state)
    pos = pd.Series(pos, index=score.index, dtype=float)
    ret = hist["Close"].pct_change().fillna(0)
    held = pos.shift(1).fillna(0)
    strat = (held * ret - held.diff().abs().fillna(0) * cost_bps / 10000)[start:]
    bh = ret[start:]
    half = len(bh) // 2
    rows = {}
    for name, sl in [("Whole period", slice(None)), ("First half", slice(0, half)), ("Second half", slice(half, None))]:
        for who, series in [("Strategy", strat), ("Buy & hold", bh)]:
            m = _metrics(series.iloc[sl])
            if m:
                rows[(name, who)] = m
    table = pd.DataFrame(rows).T
    equity = pd.DataFrame({"Strategy": (1 + strat).cumprod(), "Buy & hold": (1 + bh).cumprod()})
    return {"equity": equity, "table": table,
            "trades": int((held[start:].diff() > 0).sum()), "time_in_market": float(held[start:].mean())}
