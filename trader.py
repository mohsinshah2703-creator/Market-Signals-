"""Live trade-signal engine: candle features, next-candle outlook, buy/sell/hold advice.
Pure pandas/numpy, no network. Educational decision support, not advice."""
import numpy as np
import pandas as pd
import signals
import styles

MINUTES = {"1m": 1, "5m": 5, "15m": 15}
HORIZON = {"intraday": "next candle", "swing": "next day", "positional": "next week"}
CFG = {"intraday": (5, 0.7, 1.5), "swing": (10, 1.0, 2.5), "positional": (8, 1.5, 3.0)}  # stop lookback bars, min/max stop in ATR
THR = 0.30
EDGE = 0.52  # a pattern must have worked at least this often in the past before the app says BUY or SELL
NAMES = ["Price vs reference", "Short vs long average", "RSI", "MACD momentum", "Candle close position", "Volume confirmation", "Breakout"]

COMMODITIES = {
    "Metals": {"Gold": "GC=F", "Silver": "SI=F", "Copper": "HG=F", "Platinum": "PL=F"},
    "Energy": {"Crude oil (WTI)": "CL=F", "Brent crude": "BZ=F", "Natural gas": "NG=F"},
    "Farm": {"Corn": "ZC=F", "Wheat": "ZW=F", "Sugar": "SB=F", "Coffee": "KC=F", "Cotton": "CT=F"},
}
UNIT = {"GC=F": "per troy ounce", "SI=F": "per troy ounce", "HG=F": "per pound", "PL=F": "per troy ounce", "CL=F": "per barrel", "BZ=F": "per barrel",
        "NG=F": "per MMBtu", "ZC=F": "US cents per bushel", "ZW=F": "US cents per bushel", "SB=F": "US cents per pound", "KC=F": "US cents per pound", "CT=F": "US cents per pound"}
DRIVERS = {
    "GC=F": "Gold reacts to US interest rates and the dollar, central bank buying, inflation worries and fear in the markets. It often rises when real interest rates fall.",
    "SI=F": "Silver follows gold but also depends on industry demand (electronics, solar), so it swings more than gold.",
    "HG=F": "Copper tracks global growth, especially China's construction and manufacturing, plus mine supply and inventories.",
    "PL=F": "Platinum depends on car-catalyst and industrial demand and on limited mine supply, mainly from a few countries.",
    "CL=F": "Crude oil moves with OPEC+ production decisions, US inventories, global demand and geopolitical events.",
    "BZ=F": "Brent is the international oil benchmark and moves with the same forces as US crude: OPEC+, demand, inventories and politics.",
    "NG=F": "Natural gas is driven by weather, storage levels, production and LNG exports. It is among the most volatile markets.",
    "ZC=F": "Corn depends on weather, planting and harvest reports, ethanol demand and exports.",
    "ZW=F": "Wheat depends on weather in major growing regions, export policies and global stock levels.",
    "SB=F": "Sugar follows weather in Brazil and India, ethanol policy and export rules.",
    "KC=F": "Coffee depends on weather in Brazil and Vietnam, frost risk and stock levels.",
    "CT=F": "Cotton depends on weather, demand from textile makers and trade policy."}


def commodity_cur(sym):
    return "¢" if UNIT.get(sym, "").startswith("US cents") else "$"


def to_weekly(daily):
    cols = {"Open": "first", "High": "max", "Low": "min", "Close": "last"}
    if "Volume" in daily:
        cols["Volume"] = "sum"
    return daily.resample("W-FRI").agg(cols).dropna(subset=["Close"])


def _ema(s, n):
    return s.ewm(span=n, adjust=False).mean()


def features(df, mode, minutes=5, session=True):
    c, o, h, l = df["Close"], df["Open"], df["High"], df["Low"]
    v = df["Volume"].fillna(0) if "Volume" in df else pd.Series(0.0, index=df.index)
    f = pd.DataFrame(index=df.index)
    f["ema9"], f["ema21"], f["rsi"] = _ema(c, 9), _ema(c, 21), signals.rsi(c)
    macd = _ema(c, 12) - _ema(c, 26)
    f["hist"] = macd - _ema(macd, 9)
    ref, name = f["ema21"], "21-candle average"
    if mode == "intraday" and v.sum() > 0:
        tp = (h + l + c) / 3
        if session:
            day = df.index.normalize()
            vw = (tp * v).groupby(day).cumsum() / v.groupby(day).cumsum().replace(0, np.nan)
        else:
            vw = (tp * v).rolling(78).sum() / v.rolling(78).sum().replace(0, np.nan)
        ref, name = vw.fillna(f["ema21"]), "VWAP"
    f["ref"], f.attrs["ref_name"] = ref, name
    loc = ((c - l) / (h - l).replace(0, np.nan)).fillna(0.5)
    vr = v / v.rolling(20).mean().replace(0, np.nan)
    r = f["rsi"]
    k = pd.DataFrame(index=df.index)
    k["f1"] = np.sign(c - ref)
    k["f2"] = np.sign(f["ema9"] - f["ema21"])
    k["f3"] = np.select([r > 75, r > 55, r < 25, r < 45], [-0.5, 1.0, 0.5, -1.0], default=0.0)
    k["f4"] = np.sign(f["hist"]) * 0.5 + np.sign(f["hist"] - f["hist"].shift(1)) * 0.5
    k["f5"] = (loc - 0.5)
    k["f6"] = np.where(vr > 1.2, np.sign(c - o) * 0.5, 0.0)
    if mode == "intraday" and session:
        day = df.index.normalize()
        n, nor = df.groupby(day).cumcount(), max(1, 15 // minutes)
        first = n < nor
        orh, orl = h.where(first).groupby(day).transform("max"), l.where(first).groupby(day).transform("min")
        k["f7"] = np.where(n >= nor, np.where(c > orh, 1.0, np.where(c < orl, -1.0, 0.0)), 0.0)
    else:
        k["f7"] = np.where(c > h.rolling(20).max().shift(1), 1.0, np.where(c < l.rolling(20).min().shift(1), -1.0, 0.0))
    k = k.fillna(0.0)
    f = pd.concat([f, k], axis=1)
    f.attrs["ref_name"] = name
    f["score"] = (k.sum(axis=1) / 6.0).clip(-1, 1).where(np.arange(len(df)) >= 30)
    return f


def _explain(f, ref_name, mode, session):
    x = f.iloc[-1]
    t = lambda v: "good" if v > 0 else "bad" if v < 0 else "neutral"
    brk = "the opening range (first 15 minutes)" if mode == "intraday" and session else "the previous 20-candle range"
    return [
        {"tone": t(x.f1), "text": f"Price is {'above' if x.f1 > 0 else 'below' if x.f1 < 0 else 'at'} the {ref_name}"},
        {"tone": t(x.f2), "text": "Short-term average is " + ("above" if x.f2 > 0 else "below" if x.f2 < 0 else "level with") + " the longer one"},
        {"tone": t(x.f3), "text": f"RSI is {x.rsi:.0f}" + (", overbought, so a pullback is likelier" if x.rsi > 75 else ", showing strong momentum" if x.rsi > 55 else ", oversold, so a bounce is possible" if x.rsi < 25 else ", showing weak momentum" if x.rsi < 45 else ", neutral")},
        {"tone": t(x.f4), "text": "MACD momentum is " + ("positive and rising" if x.f4 > 0.5 else "positive" if x.f4 > 0 else "negative and falling" if x.f4 < -0.5 else "negative" if x.f4 < 0 else "flat")},
        {"tone": t(x.f5), "text": "Last candle closed " + ("near its high" if x.f5 > 0.25 else "near its low" if x.f5 < -0.25 else "in the middle of its range")},
        {"tone": t(x.f6), "text": ("Heavy volume on an up candle" if x.f6 > 0 else "Heavy volume on a down candle") if x.f6 else "Volume is normal, so no extra confirmation"},
        {"tone": t(x.f7), "text": ("Broke above " if x.f7 > 0 else "Broke below " if x.f7 < 0 else "Still inside ") + brk}]


def analyse(df, mode, minutes=5, cut=None, session=True, now=None, horizon_days=1):
    """df: OHLC(V) candles. cut: analyse as if standing at this time (candles before it are known)."""
    nxt = None
    if cut is not None:
        nxt = df.loc[df.index >= cut].head(1)
        df = df.loc[df.index < cut]
    elif now is not None and mode == "intraday" and len(df) and df.index[-1] + pd.Timedelta(minutes=minutes) > now:
        df = df.iloc[:-1]  # the last candle is still forming
    if len(df) < 60:
        raise ValueError("Not enough candles yet to analyse. Try a later time or a smaller candle size.")
    f = features(df, mode, minutes, session)
    c = df["Close"]
    s = f["score"].iloc[-1]
    if pd.isna(s):
        raise ValueError("Not enough candles yet to analyse.")
    x, last = f.iloc[-1], float(c.iloc[-1])
    up_next = (c.shift(-1) > c).iloc[:-1]
    sc = f["score"].iloc[:-1]
    ok = sc.notna()
    base = float(up_next[ok].mean()) if ok.any() else float("nan")
    mu, md = ok & (sc >= THR), ok & (sc <= -THR)
    up_rate, n_up = (float(up_next[mu].mean()) if mu.any() else float("nan")), int(mu.sum())
    dn_rate, n_dn = (float(1 - up_next[md].mean()) if md.any() else float("nan")), int(md.sum())
    if s >= THR:
        d, rate, n, b = "Up", up_rate, n_up, base
    elif s <= -THR:
        d, rate, n, b = "Down", dn_rate, n_dn, 1 - base
    else:
        d, rate, n, b = "Sideways", float("nan"), int((ok & (sc.abs() < THR)).sum()), float("nan")
    works = (not np.isnan(rate)) and n >= 20 and rate >= EDGE
    label = d if d == "Sideways" or works else "No clear edge"
    conf = "Medium" if works and rate >= 0.55 and n >= 50 else "Low"
    step = pd.Timedelta(minutes=minutes) if mode == "intraday" else pd.Timedelta(days=7 if mode == "positional" else 1)
    a = styles.atr(df).iloc[-1]
    if pd.isna(a) or a <= 0:
        a = float(c.diff().abs().tail(14).mean()) or last * 0.005
    lb, lo_k, hi_k = CFG[mode]
    buy = s >= THR and last > x.ref and x.ema9 > x.ema21 and x.rsi < 75 and up_rate >= EDGE and n_up >= 20
    sell = s <= -THR and last < x.ref and x.ema9 < x.ema21 and x.rsi > 25 and dn_rate >= EDGE and n_dn >= 20
    plan = None
    if buy:
        dist = float(np.clip(last - df["Low"].tail(lb).min(), lo_k * a, hi_k * a))
        plan = {"side": "long", "entry": last, "stop": last - dist, "target": last + 2 * dist, "rr": 2.0,
                "note": f"Buy near {last:,.2f}, or on a move above the last candle's high of {float(df['High'].iloc[-1]):,.2f}. The stop sits under the recent low, between {lo_k:g} and {hi_k:g} times the usual candle range (ATR)."}
    elif sell:
        dist = float(np.clip(df["High"].tail(lb).max() - last, lo_k * a, hi_k * a))
        plan = {"side": "short", "entry": last, "stop": last + dist, "target": last - 2 * dist, "rr": 2.0,
                "note": f"Sell or short near {last:,.2f}. The stop sits above the recent high, between {lo_k:g} and {hi_k:g} times the usual candle range (ATR). Short selling carries bigger risk."}
    lows, highs = float(df["Low"].tail(lb).min()), float(df["High"].tail(lb).max())
    long_exit = last < x.ema21 or s <= -THR
    short_exit = last > x.ema21 or s >= THR
    trail_l, trail_s = min(lows, last - 0.3 * a), max(highs, last + 0.3 * a)
    hold = {"long": {"action": "EXIT" if long_exit else "HOLD", "level": trail_l,
                     "text": "Momentum has turned down or price lost its average. Consider exiting or tightening your stop." if long_exit else f"Trend is intact. Keep the stop under {trail_l:,.2f} and raise it as price rises."},
            "short": {"action": "COVER" if short_exit else "HOLD", "level": trail_s,
                      "text": "Momentum has turned up or price reclaimed its average. Consider covering the short." if short_exit else f"Downtrend is intact. Keep the stop above {trail_s:,.2f} and lower it as price falls."}}
    bc = (f["score"] >= THR) & (c > f["ref"]) & (f["ema9"] > f["ema21"]) & (f["rsi"] < 75)
    scn = (f["score"] <= -THR) & (c < f["ref"]) & (f["ema9"] < f["ema21"]) & (f["rsi"] > 25)
    markers = [{"time": t, "type": "BUY", "price": float(df["Low"][t] * 0.999)} for t in f.index[bc & ~bc.shift(1, fill_value=False)]] + \
              [{"time": t, "type": "SELL", "price": float(df["High"][t] * 1.001)} for t in f.index[scn & ~scn.shift(1, fill_value=False)]]
    actual = None
    if nxt is not None and len(nxt):
        o_, c_ = float(nxt["Open"].iloc[0]), float(nxt["Close"].iloc[0])
        actual = {"time": nxt.index[0], "dir": "Up" if c_ > last else "Down" if c_ < last else "Flat", "close": c_, "open": o_}
    return {"action": "BUY" if buy else "SELL" if sell else "WAIT", "direction": label, "raw_direction": d, "score": float(s), "rate": rate, "n": n, "base": b,
            "confidence": conf, "last": last, "last_time": df.index[-1], "next_start": df.index[-1] + step, "reasons": _explain(f, f.attrs.get("ref_name", ""), mode, session),
            "plan": plan, "hold": hold, "markers": markers, "feat": f, "df": df, "actual": actual, "ref_name": f.attrs.get("ref_name", ""), "horizon": HORIZON[mode]}
