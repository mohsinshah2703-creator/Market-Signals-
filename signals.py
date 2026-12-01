"""Scoring engine. Pure pandas/numpy, no network. Same rules as the demo dashboard."""
import re
import numpy as np
import pandas as pd

WEIGHTS = {"Technical": 0.30, "Fundamental": 0.30, "Sentiment": 0.20, "Macro": 0.20}
BUY_AT, SELL_BELOW = 68, 45


def label_for(score):
    return "Buy" if score >= BUY_AT else "Hold" if score >= SELL_BELOW else "Sell"


def _isnum(x):
    return isinstance(x, (int, float, np.floating, np.integer)) and not np.isnan(x)


def _r(group, tone, text):
    return {"group": group, "tone": tone, "text": text}


# ---------- indicators ----------
def rsi(close, n=14):
    d = close.diff()
    up, dn = d.clip(lower=0), (-d).clip(lower=0)
    au = up.ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    ad = dn.ewm(alpha=1 / n, adjust=False, min_periods=n).mean()
    with np.errstate(divide="ignore", invalid="ignore"):
        return 100 - 100 / (1 + au / ad)


def add_indicators(df):
    c = df["Close"]
    out = pd.DataFrame(index=df.index)
    out["close"] = c
    out["sma50"] = c.rolling(50).mean()
    out["sma200"] = c.rolling(200).mean()
    out["rsi"] = rsi(c)
    macd = c.ewm(span=12, adjust=False).mean() - c.ewm(span=26, adjust=False).mean()
    out["macd_hist"] = macd - macd.ewm(span=9, adjust=False).mean()
    if "Volume" in df.columns:
        v = df["Volume"].replace(0, np.nan)
        out["vol_ratio"] = v.rolling(10).mean() / v.rolling(50).mean()
    else:
        out["vol_ratio"] = np.nan
    return out


# ---------- technical ----------
def technical_score_series(ind):
    """0-100 technical score for every day (used by the app and the backtester)."""
    r = ind["rsi"]
    rsi_pts = np.select([r > 70, r < 30, (r >= 40) & (r <= 65)], [5, 15, 20], default=10)
    score = (
        (ind["close"] > ind["sma200"]) * 25
        + (ind["sma50"] > ind["sma200"]) * 20
        + (ind["close"] > ind["sma50"]) * 10
        + (ind["macd_hist"] > 0) * 15
        + ((ind["vol_ratio"] > 1) & (ind["close"] > ind["sma50"])) * 10
        + rsi_pts
    ).astype(float)
    return score.where(ind["sma200"].notna() & r.notna())


def technical_part(ind):
    score = technical_score_series(ind).dropna().iloc[-1]
    x = ind.iloc[-1]
    G, R = "Technical", []
    if x.close > x.sma200:
        R.append(_r(G, "good", "Price is above the 200-day average, a long-term uptrend"))
    else:
        R.append(_r(G, "bad", "Price is below the 200-day average, a long-term downtrend"))
    if x.sma50 > x.sma200:
        R.append(_r(G, "good", "50-day average is above the 200-day average"))
    else:
        R.append(_r(G, "bad", "50-day average is below the 200-day average"))
    if x.rsi > 70:
        R.append(_r(G, "bad", f"RSI is {x.rsi:.0f}, overbought, so a pullback is more likely"))
    elif x.rsi < 30:
        R.append(_r(G, "good", f"RSI is {x.rsi:.0f}, oversold, so a bounce is possible"))
    else:
        R.append(_r(G, "neutral", f"RSI is {x.rsi:.0f}, not stretched either way"))
    R.append(_r(G, "good" if x.macd_hist > 0 else "bad", "MACD momentum is " + ("positive" if x.macd_hist > 0 else "negative")))
    if x.vol_ratio > 1 and x.close > x.sma50:
        R.append(_r(G, "good", "Volume is rising along with the price"))
    return float(score), R


# ---------- fundamentals (from Yahoo Finance info) ----------
def fundamental_part(info):
    G, R, pts, mx = "Fundamental", [], 0.0, 0
    g = info.get("earningsGrowth")
    if not _isnum(g):
        g = info.get("revenueGrowth")
    if _isnum(g):
        g *= 100
        pts += min(max(g, 0), 25) / 25 * 30
        mx += 30
        R.append(_r(G, "good" if g >= 15 else "bad" if g < 5 else "neutral", f"Growth is about {g:.0f}% a year"))
    pe = info.get("trailingPE")
    if _isnum(pe):
        mx += 25
        if pe <= 0:
            R.append(_r(G, "bad", "The company is not profitable (no meaningful P/E)"))
        else:
            pts += 25 if pe < 15 else 18 if pe < 25 else 10 if pe < 40 else 5
            R.append(_r(G, "good" if pe < 15 else "bad" if pe >= 40 else "neutral", f"P/E ratio is {pe:.1f}"))
    de = info.get("debtToEquity")
    if _isnum(de):
        de /= 100
        mx += 20
        pts += 20 if de < 0.5 else 12 if de < 1.5 else 4
        R.append(_r(G, "good" if de < 0.5 else "bad" if de >= 1.5 else "neutral", f"Debt to equity is {de:.2f}"))
    roe = info.get("returnOnEquity")
    if _isnum(roe):
        roe *= 100
        mx += 25
        pts += 25 if roe >= 20 else 15 if roe >= 12 else 5
        R.append(_r(G, "good" if roe >= 20 else "bad" if roe < 12 else "neutral", f"Return on equity is {roe:.0f}%"))
    return (pts / mx * 100 if mx else None), R


# ---------- sentiment (simple keyword scoring of recent headlines) ----------
POS = set("beat beats surge surges soar soars record growth gain gains rise rises rally upgrade upgraded strong profit profits win wins expands expansion boost outperform bullish approval approved buyback dividend jumps climbs".split())
NEG = set("miss misses fall falls drop drops plunge plunges loss losses cut cuts downgrade downgraded weak fraud probe lawsuit investigation recall decline declines slump bearish warning warns fine fined layoffs default tumble tumbles slides selloff".split())


def sentiment_part(headlines):
    if not headlines:
        return None, []
    vals, R = [], []
    for h in headlines:
        w = re.findall(r"[a-z]+", h.lower())
        s = int(np.sign(sum(x in POS for x in w) - sum(x in NEG for x in w)))
        vals.append(s)
        if len(R) < 4:
            R.append(_r("Sentiment", "good" if s > 0 else "bad" if s < 0 else "neutral", "News: " + h))
    return 50 + 50 * float(np.mean(vals)), R


# ---------- macro / market backdrop (computed from the benchmark index) ----------
def macro_part(bench, name):
    if bench is None or len(bench) < 210:
        return None, []
    ind = add_indicators(bench)
    c, x = ind["close"], ind.iloc[-1]
    ret63 = c.iloc[-1] / c.iloc[-64] - 1
    vol = c.pct_change().tail(20).std() * np.sqrt(252)
    G, R, pts = "Macro", [], 0
    if x.close > x.sma200:
        pts += 30; R.append(_r(G, "good", f"{name} is above its 200-day average"))
    else:
        R.append(_r(G, "bad", f"{name} is below its 200-day average"))
    if x.sma50 > x.sma200:
        pts += 20
    if ret63 > 0:
        pts += 20; R.append(_r(G, "good", f"{name} is up {ret63 * 100:.1f}% over 3 months"))
    else:
        R.append(_r(G, "bad", f"{name} is down {abs(ret63) * 100:.1f}% over 3 months"))
    pts += 30 if vol < 0.12 else 20 if vol < 0.20 else 10 if vol < 0.30 else 0
    R.append(_r(G, "good" if vol < 0.15 else "bad" if vol >= 0.25 else "neutral", f"Recent market volatility is {vol * 100:.0f}% a year"))
    return float(pts), R


# ---------- combine ----------
def analyze(hist, info=None, headlines=None, bench=None, bench_name="market"):
    hist = hist.dropna(subset=["Close"])
    ind = add_indicators(hist)
    if ind["sma200"].dropna().empty:
        raise ValueError("Not enough price history (need at least 200 trading days).")
    t, tr = technical_part(ind)
    f, fr = fundamental_part(info or {})
    s, sr = sentiment_part(headlines or [])
    m, mr = macro_part(bench, bench_name)
    parts = {"Technical": t, "Fundamental": f, "Sentiment": s, "Macro": m}
    avail = {k: v for k, v in parts.items() if v is not None}
    total = sum(v * WEIGHTS[k] for k, v in avail.items()) / sum(WEIGHTS[k] for k in avail)
    c = ind["close"]
    return {
        "total": int(round(total)),
        "label": label_for(round(total)),
        "parts": {k: (None if v is None else int(round(v))) for k, v in parts.items()},
        "missing": [k for k, v in parts.items() if v is None],
        "reasons": tr + fr + sr + mr,
        "ind": ind,
        "last": float(c.iloc[-1]),
        "chg": float(c.iloc[-1] / c.iloc[-2] - 1),
        "ret3m": float(c.iloc[-1] / c.iloc[-64] - 1) if len(c) > 64 else float("nan"),
    }
