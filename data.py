"""All network access lives here (Yahoo Finance via yfinance)."""
import numpy as np
import pandas as pd
import yfinance as yf


def fetch_history(ticker, period="5y"):
    df = yf.Ticker(ticker).history(period=period, auto_adjust=True)
    if df is None or df.empty:
        raise ValueError(f"No price data for '{ticker}'. Check the symbol (for example RELIANCE.NS or AAPL).")
    if df.index.tz is not None:
        df.index = df.index.tz_localize(None)
    cols = [c for c in ["Open", "High", "Low", "Close", "Volume"] if c in df.columns]
    return df[cols].dropna(subset=["Close"])


def fetch_info(ticker):
    try:
        return yf.Ticker(ticker).info or {}
    except Exception:
        return {}


def fetch_headlines(ticker, limit=8):
    try:
        items = yf.Ticker(ticker).news or []
    except Exception:
        return []
    out = []
    for it in items[:limit]:
        title = it.get("title") or (it.get("content") or {}).get("title")
        if title:
            out.append(title)
    return out


def currency_symbol(ticker):
    t = ticker.upper()
    if t.endswith((".NS", ".BO")) or t in ("^NSEI", "^BSESN"):
        return "₹"
    if t.endswith(".HK") or t == "^HSI":
        return "HK$"
    if t.endswith((".SS", ".SZ")):
        return "¥"
    return "$"


def benchmark_for(ticker):
    """Index used to judge the overall market backdrop for a symbol."""
    t = ticker.upper()
    if t.endswith((".NS", ".BO")) or t in ("^NSEI", "^BSESN"):
        return "^NSEI", "India (Nifty 50)"
    if t.endswith(".HK") or t == "^HSI":
        return "^HSI", "Hong Kong (Hang Seng)"
    if t.endswith((".SS", ".SZ")):
        return "000001.SS", "China (Shanghai Composite)"
    return "^GSPC", "US (S&P 500)"


def fetch_intraday(ticker):
    """Today's trading in 5-minute bars (or the latest session if the market is closed)."""
    t = yf.Ticker(ticker)
    df = t.history(period="1d", interval="5m")
    if df is None or df.empty:
        df = t.history(period="5d", interval="15m")
    if df is None or df.empty:
        raise ValueError("no intraday data (the market may be closed, or this symbol has no intraday feed)")
    if df.index.tz is not None:
        df.index = df.index.tz_localize(None)
    return df.dropna(subset=["Close"])


def day_summary(intra, hist):
    """Describe the latest trading session. Pure function: no network."""
    intra = intra.dropna(subset=["Close"])
    if intra.empty:
        raise ValueError("no intraday data")
    day = intra.index[-1].normalize()
    s = intra[intra.index.normalize() == day]
    before = hist["Close"][hist.index.normalize() < day]
    o = float(s["Open"].iloc[0])
    prev = float(before.iloc[-1]) if len(before) else o
    hi, lo, last = float(s["High"].max()), float(s["Low"].min()), float(s["Close"].iloc[-1])
    vol = float(s["Volume"].sum()) if "Volume" in s else 0.0
    avg = float(hist["Volume"].tail(20).mean()) if "Volume" in hist else 0.0
    vr = vol / avg if avg > 0 and vol > 0 else float("nan")
    chg = last / prev - 1
    gap = o / prev - 1
    rng = (hi - lo) / prev
    pos = (last - lo) / (hi - lo) if hi > lo else 0.5
    story = []
    story.append(("good" if chg >= 0 else "bad", f"{'Up' if chg >= 0 else 'Down'} {abs(chg) * 100:.2f}% compared with the previous close."))
    if abs(gap) < 0.001:
        story.append(("neutral", "Opened close to the previous close."))
    else:
        story.append(("good" if gap > 0 else "bad", f"Opened {abs(gap) * 100:.2f}% {'higher' if gap > 0 else 'lower'} than the previous close."))
    story.append(("neutral", f"Moved within a {rng * 100:.2f}% range during the session."))
    story.append(("good" if pos > 0.8 else "bad" if pos < 0.2 else "neutral",
                  "Now trading near the high of the day." if pos > 0.8 else "Now trading near the low of the day." if pos < 0.2 else "Now trading in the middle of the day's range."))
    if not np.isnan(vr):
        story.append(("neutral", f"Volume so far is {vr * 100:.0f}% of the 20-day average" + (", which is heavy." if vr > 1.5 else ", which is light." if vr < 0.5 else "."))) 
    return {"date": day, "prev": prev, "open": o, "high": hi, "low": lo, "last": last, "change": last - prev, "change_pct": chg,
            "gap_pct": gap, "range_pct": rng, "pos": pos, "volume": vol, "vol_ratio": vr, "session": s, "last_time": s.index[-1], "story": story}


def company_profile(info):
    keys = ["longName", "shortName", "sector", "industry", "country", "city", "state", "website", "fullTimeEmployees",
            "longBusinessSummary", "marketCap", "sharesOutstanding", "floatShares", "trailingPE", "forwardPE", "trailingEps",
            "dividendRate", "beta", "fiftyTwoWeekHigh", "fiftyTwoWeekLow", "priceToBook", "profitMargins", "totalRevenue",
            "debtToEquity", "returnOnEquity", "exchange", "companyOfficers"]
    p = {k: (info or {}).get(k) for k in keys}
    p["has_profile"] = bool(p["longBusinessSummary"] or p["sector"] or p["marketCap"])
    return p


def fetch_candles(ticker, interval="5m"):
    """Recent intraday candles plus the current exchange time (naive). Yahoo data can be delayed."""
    period = {"1m": "5d", "5m": "30d", "15m": "60d"}[interval]
    df = yf.Ticker(ticker).history(period=period, interval=interval)
    if df is None or df.empty:
        raise ValueError(f"no {interval} candles for {ticker} right now (the market may be closed, or the symbol has no intraday feed)")
    tz = df.index.tz
    now = pd.Timestamp.now(tz=tz).tz_localize(None) if tz is not None else pd.Timestamp.now()
    if tz is not None:
        df.index = df.index.tz_localize(None)
    cols = [c for c in ["Open", "High", "Low", "Close", "Volume"] if c in df.columns]
    return df[cols].dropna(subset=["Close"]), now
