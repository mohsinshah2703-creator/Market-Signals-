"""All network access lives here (Yahoo Finance via yfinance)."""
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
