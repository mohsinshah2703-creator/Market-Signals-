"""Trading-style setup checks. Pure pandas/numpy, no network. Educational, not advice."""
import numpy as np
import pandas as pd


def atr(hist, n=14):
    c = hist["Close"]
    if {"High", "Low"} <= set(hist.columns):
        pc = c.shift(1)
        tr = pd.concat([hist["High"] - hist["Low"], (hist["High"] - pc).abs(), (hist["Low"] - pc).abs()], axis=1).max(axis=1)
    else:
        tr = c.diff().abs()
    return tr.rolling(n).mean()


def _c(tone, text):
    return {"tone": tone, "text": text}


def _res(verdict, tone, checks, plan=None):
    return {"verdict": verdict, "tone": tone, "checks": checks, "plan": plan}


def _plan(side, entry, stop, rr=2.0, note=""):
    risk = abs(entry - stop)
    target = entry + rr * risk if side == "long" else entry - rr * risk
    return {"side": side, "entry": float(entry), "stop": float(stop), "target": float(target), "rr": rr, "note": note}


def _na(msg):
    return _res("Not enough data", "neutral", [_c("neutral", msg)])


def _ok(*vals):
    return all(v is not None and not pd.isna(v) for v in vals)


# ---------------- Intraday ----------------
def intraday(s, hist):
    if s is None or len(s) < 4:
        return _na("Not enough intraday bars yet. Try again after the market has been open for a while.")
    a = atr(hist).iloc[-1]
    first = s[s.index < s.index[0] + pd.Timedelta(minutes=15)]
    if len(first) < 1:
        first = s.iloc[:1]
    orh, orl = float(first["High"].max()), float(first["Low"].min())
    last = float(s["Close"].iloc[-1])
    vwap = None
    if "Volume" in s and s["Volume"].sum() > 0:
        tp = (s["High"] + s["Low"] + s["Close"]) / 3
        vwap = float((tp * s["Volume"]).cumsum().iloc[-1] / s["Volume"].cumsum().iloc[-1])
    checks = []
    if vwap is not None:
        checks.append(_c("good" if last > vwap else "bad", "Price is " + ("above" if last > vwap else "below") + " VWAP, the day's volume-weighted average price"))
    else:
        checks.append(_c("neutral", "VWAP is not available because this symbol has no volume data"))
    if last > orh:
        checks.append(_c("good", "Price is above the opening range high, a breakout to the upside"))
    elif last < orl:
        checks.append(_c("bad", "Price is below the opening range low, a breakdown"))
    else:
        checks.append(_c("neutral", "Price is still inside the opening range (first 15 minutes)"))
    if _ok(a):
        ratio = (float(s["High"].max()) - float(s["Low"].min())) / a
        checks.append(_c("bad" if ratio < 0.5 else "neutral" if ratio > 1.5 else "good",
                         f"Today's range is {ratio:.1f} times the usual daily range (ATR)" + (", so profit room is limited" if ratio < 0.5 else ", so chasing is risky" if ratio > 1.5 else ", a normal amount of movement")))
    if "Volume" in s and s["Volume"].sum() > 0 and len(s) >= 12:
        rv = s["Volume"].tail(6).mean() / s["Volume"].mean()
        checks.append(_c("good" if rv > 1 else "neutral", "Volume in the latest bars is " + ("above" if rv > 1 else "below") + " the day's average"))
    long_ok = last > orh and (vwap is None or last > vwap)
    short_ok = last < orl and (vwap is None or last < vwap)
    if not _ok(a):
        return _res("No clear setup", "neutral", checks)
    if long_ok:
        entry = max(last, orh)
        stops = [orl] + ([vwap] if vwap is not None and vwap < entry else [])
        stop = max(stops)
        stop = min(stop, entry - 0.1 * a)
        stop = max(stop, entry - 0.6 * a)
        return _res("Long setup present", "good", checks, _plan("long", entry, stop, 2.0, "Stop sits under the opening range or VWAP, never wider than 0.6 times ATR. Close the trade before the market closes."))
    if short_ok:
        entry = min(last, orl)
        stops = [orh] + ([vwap] if vwap is not None and vwap > entry else [])
        stop = min(stops)
        stop = max(stop, entry + 0.1 * a)
        stop = min(stop, entry + 0.6 * a)
        return _res("Short-side setup present", "bad", checks, _plan("short", entry, stop, 2.0, "Short selling is a same-day trade only and carries bigger risk. Close it before the market closes."))
    return _res("No clear setup", "neutral", checks)


# ---------------- Swing ----------------
def swing(hist, ind):
    c = hist["Close"]
    if len(c) < 210:
        return _na("Need at least 210 days of history.")
    last, a = float(c.iloc[-1]), atr(hist).iloc[-1]
    s20, s50, s200 = c.rolling(20).mean().iloc[-1], ind["sma50"].iloc[-1], ind["sma200"].iloc[-1]
    r, h0, h3, vr = ind["rsi"].iloc[-1], ind["macd_hist"].iloc[-1], ind["macd_hist"].iloc[-4], ind["vol_ratio"].iloc[-1]
    hi20 = (hist["High"] if "High" in hist else c).iloc[-21:-1].max()
    low10 = (hist["Low"] if "Low" in hist else c).iloc[-10:].min()
    up = last > s50 > s200
    ext = last / s50 - 1
    breakout = last > hi20 and (pd.isna(vr) or vr > 1.2)
    pullback = up and 38 <= r <= 55 and min(abs(last / s20 - 1), abs(ext)) <= 0.03
    ch = [_c("good" if up else "bad", "Uptrend: price is above the 50-day average, which is above the 200-day" if up else "Trend is not a clean uptrend (price, 50-day and 200-day averages are not in order)"),
          _c("bad" if r > 70 else "good" if 38 <= r <= 55 else "neutral", f"RSI is {r:.0f}" + (", overbought" if r > 70 else ", cooled off, which suits pullback entries" if 38 <= r <= 55 else "")),
          _c("good" if h0 > h3 else "bad", "MACD momentum is " + ("rising" if h0 > h3 else "falling") + " compared with 3 days ago"),
          _c("good" if breakout else "neutral", "Closed above the 20-day high" + (" on strong volume" if breakout else ", but without enough volume" if last > hi20 else "") if last > hi20 else "Has not closed above the 20-day high"),
          _c("bad" if ext > 0.12 else "neutral", f"Price is {ext * 100:+.1f}% from the 50-day average" + (", stretched, so chasing is risky" if ext > 0.12 else ""))]
    if last < s200:
        return _res("Avoid longs: downtrend", "bad", ch)
    if breakout:
        v, t = "Breakout setup", "good"
    elif pullback:
        v, t = "Pullback setup", "good"
    elif up and (r > 70 or ext > 0.12):
        v, t = "Overextended: wait for a dip", "neutral"
    else:
        v, t = "No clear setup", "neutral"
    plan = None
    if t == "good" and _ok(a):
        plan = _plan("long", last, last - 2 * a, 2.0, f"Stop is 2 times ATR below the entry. The recent 10-day low is {low10:,.2f} for reference. Trail the stop up under the 10-day low as the price rises.")
    return _res(v, t, ch, plan)


# ---------------- Positional ----------------
def positional(hist, ind, bench=None):
    c = hist["Close"]
    if len(c) < 260:
        return _na("Need at least 260 days of history.")
    last, a = float(c.iloc[-1]), atr(hist).iloc[-1]
    s50, s200, s200p = ind["sma50"].iloc[-1], ind["sma200"].iloc[-1], ind["sma200"].iloc[-21]
    r126, fh = last / c.iloc[-127] - 1, last / c.tail(252).max() - 1
    ch = [_c("good" if last > s200 else "bad", "Price is " + ("above" if last > s200 else "below") + " the 200-day average"),
          _c("good" if s50 > s200 else "bad", "50-day average is " + ("above" if s50 > s200 else "below") + " the 200-day average"),
          _c("good" if s200 > s200p else "bad", "The 200-day average is " + ("rising" if s200 > s200p else "falling")),
          _c("good" if r126 > 0 else "bad", f"6-month return is {r126 * 100:+.1f}%"),
          _c("good" if fh > -0.15 else "bad", f"Price is {abs(fh) * 100:.1f}% below its 1-year high" + (", close to the high" if fh > -0.15 else ", far from the high"))]
    if bench is not None and len(bench) > 130:
        rs = r126 - (bench.iloc[-1] / bench.iloc[-127] - 1)
        ch.append(_c("good" if rs > 0 else "bad", f"Over 6 months it has {'beaten' if rs > 0 else 'lagged'} its market index by {abs(rs) * 100:.1f} points"))
    ratio = sum(x["tone"] == "good" for x in ch) / len(ch)
    v, t = ("Strong trend", "good") if ratio >= 0.8 else ("Mixed trend", "neutral") if ratio >= 0.5 else ("Weak trend", "bad")
    plan = None
    if t != "bad" and last > s50 and _ok(a):
        plan = _plan("long", last, float(s50 - a), 2.0, "Stop sits one ATR under the 50-day average. Trail it up under the 50-day average as the trend continues. A close below the 200-day average is a signal that the trend has failed.")
    return _res(v, t, ch, plan)


# ---------------- Long-term ----------------
def longterm(hist, ind, info):
    c, info = hist["Close"], info or {}
    ch = []
    yrs = len(c) / 252
    if yrs >= 2:
        cagr = (c.iloc[-1] / c.iloc[0]) ** (1 / yrs) - 1
        ch.append(_c("good" if cagr > 0 else "bad", f"Price has grown about {cagr * 100:.1f}% a year over the last {yrs:.0f} years"))
    mdd = (c / c.cummax() - 1).min()
    ch.append(_c("bad" if mdd < -0.5 else "neutral", f"Worst fall from a peak in that period was {abs(mdd) * 100:.0f}%. Expect falls like this again."))
    g = info.get("earningsGrowth") if _ok(info.get("earningsGrowth")) else info.get("revenueGrowth")
    if _ok(g):
        ch.append(_c("good" if g >= 0.10 else "bad" if g < 0 else "neutral", f"Growth is about {g * 100:.0f}% a year"))
    if _ok(info.get("returnOnEquity")):
        roe = info["returnOnEquity"]
        ch.append(_c("good" if roe >= 0.15 else "bad" if roe < 0.08 else "neutral", f"Return on equity is {roe * 100:.0f}%"))
    if _ok(info.get("debtToEquity")):
        de = info["debtToEquity"] / 100
        ch.append(_c("good" if de < 1 else "bad" if de >= 2 else "neutral", f"Debt to equity is {de:.2f}" + (" (banks naturally run higher)" if de >= 2 else "")))
    if _ok(info.get("trailingPE")):
        pe = info["trailingPE"]
        ch.append(_c("bad" if pe <= 0 or pe >= 40 else "good" if pe < 25 else "neutral", "Not profitable over the past year" if pe <= 0 else f"P/E is {pe:.1f}" + (", expensive" if pe >= 40 else "")))
    s200 = ind["sma200"].iloc[-1]
    if _ok(s200):
        ch.append(_c("good" if c.iloc[-1] > s200 else "bad", "Price is " + ("above" if c.iloc[-1] > s200 else "below") + " the 200-day average" + ("" if c.iloc[-1] > s200 else ", so wait for the trend to stabilise")))
    ratio = sum(x["tone"] == "good" for x in ch) / max(len(ch), 1)
    v, t = ("Worth deeper research", "good") if ratio >= 0.7 else ("Mixed case", "neutral") if ratio >= 0.45 else ("Weak case", "bad")
    return _res(v, t, ch, None)


def tranche_plan(capital, last, parts=4, step=0.05):
    """Buy in parts: first part now, the rest on dips of `step` each."""
    rows = []
    for k in range(parts):
        price = last * (1 - step * k)
        money = capital / parts
        rows.append({"Part": k + 1, "Buy at": round(price, 2), "Fall from now": f"{-step * k * 100:.0f}%", "Money": round(money, 2), "Shares": int(money // price)})
    return rows


def size_position(capital, risk_pct, entry, stop, target=None, cost_pct=0.1, leverage=1.0):
    risk_per = abs(entry - stop)
    if capital <= 0 or entry <= 0 or risk_per <= 0:
        raise ValueError("Capital, entry and stop-loss must be valid and different from each other.")
    qty = min(int((capital * risk_pct / 100) // risk_per), int(capital * leverage // entry))
    value = qty * entry
    cost = value * cost_pct / 100
    out = {"qty": qty, "value": value, "cost": cost, "loss_at_stop": qty * risk_per + cost, "gain_at_target": None}
    if target is not None:
        out["gain_at_target"] = qty * abs(target - entry) - cost
    return out


# ---------------- Education text (shown in the app) ----------------
GUIDE = {
 "Intraday": [
  ("What it is", ["Buying and selling within the same day. Nothing is held overnight, so there is no overnight gap risk, but costs and speed matter much more.", "Holding time: minutes to hours. In India, intraday (MIS) positions are squared off automatically by the broker shortly before the market closes."]),
  ("Tools traders use", ["Opening range: the high and low of the first 15 to 30 minutes.", "VWAP: the day's volume-weighted average price. Price above it favours buyers, below it favours sellers.", "Previous day's high and low, the size of the opening gap, and volume."]),
  ("Common setups", ["Opening range breakout: wait 15 minutes, buy a move above the range high with a stop under the range low (or the reverse for a short sale).", "VWAP trend: when price is above VWAP, look for dips toward VWAP; when below, expect rallies to fail there.", "Gap and go versus gap fill: a gap with heavy volume often continues, while a gap on thin volume often fades."]),
  ("Risk rules", ["Risk a fixed small amount per trade, such as 0.5% to 1% of capital, and place the stop-loss as you enter.", "Set a daily loss limit. If you lose 2% to 3% of capital, stop for the day.", "Never add to a losing trade, and never move the stop-loss further away."]),
  ("Costs", ["Brokerage, taxes such as STT, exchange charges, GST and slippage hit every trade. Many small trades can lose money even with a decent win rate. Check your broker's charge calculator, because rates change."]),
  ("Common mistakes", ["Overtrading, revenge trading after a loss, using too much leverage, and trading thin, illiquid stocks.", "SEBI found that 71% of individual intraday traders in the equity cash market lost money in FY2022-23, and the share was higher for very frequent traders."])],
 "Swing": [
  ("What it is", ["Holding a stock for a few days to a few weeks to capture one swing within a trend. It uses daily charts, and you carry overnight gap risk."]),
  ("Tools traders use", ["20, 50 and 200-day averages, RSI, MACD, ATR (the usual daily movement), volume, support and resistance levels, and candlestick patterns."]),
  ("Common setups", ["Trend pullback: in an uptrend, buy a dip to the 20 or 50-day average once RSI has cooled to about 40 to 55.", "Breakout: a close above the 20-day high on volume at least 1.2 times normal.", "Mean reversion (riskier): an oversold RSI below 30 inside a longer uptrend."]),
  ("Entries, stops and targets", ["Stop-loss: below the recent swing low, or about 2 times ATR below the entry.", "Target: at least 2 times the amount you risk. A trade risking 1 to make 2 only needs to win about 1 in 3 times to break even before costs.", "Trail the stop up under the 10-day low as the price rises."]),
  ("Risk rules", ["Risk about 1% of capital per trade, and limit open trades (for example 3 to 5) and trades in the same sector.", "Check result dates. Earnings can gap a stock far past your stop-loss.", "Trade with the market. When the main index is below its 200-day average, long setups fail more often."]),
  ("Costs and tax", ["Overnight holding means delivery charges. In India, listed equity held under 12 months is taxed as short-term capital gains. Check the current rate and rules."]),
  ("Common mistakes", ["Buying a stock after a huge run-up, moving the stop-loss down, and hoping a losing trade will recover."])],
 "Positional": [
  ("What it is", ["Holding for weeks to several months to follow a bigger trend, using daily and weekly charts. Stops are wider, so positions are smaller."]),
  ("Tools traders use", ["50 and 200-day averages, relative strength against the market index, distance from the 52-week high, sector trends, weekly closes, and fundamentals as a filter."]),
  ("Common setups", ["Buy leaders: price above a rising 200-day average, 50-day above 200-day, strong relative strength, close to the 52-week high.", "Add on pullbacks to the 50-day average while the trend is intact.", "Exit on a close below the 50-day average (faster) or the 200-day average (more patient)."]),
  ("Risk rules", ["Use a stop about one ATR under the 50-day average, or 2 to 3 times ATR from the entry. Wider stop means fewer shares.", "Spread positions across sectors. Rates, elections and results can move a whole sector at once."]),
  ("Costs and tax", ["Holding under 12 months counts as short-term and over 12 months as long-term for listed equity in India. Rates and exemptions change, so check the current rules."]),
  ("Common mistakes", ["Turning a short trade into a long investment because it lost money, and averaging down in a downtrend."])],
 "Long-term": [
  ("What it is", ["Owning part of a business for years and letting profits compound. Business quality and price matter far more than short-term charts."]),
  ("What investors check", ["Earnings and revenue growth that lasts for years, return on equity of about 15% or more, and low debt.", "Valuation against its own history and peers, a durable edge (a moat), good management and governance, and promoter pledging in India."]),
  ("How investors act", ["Invest regularly (a SIP), or buy in parts instead of all at once. The Tranche plan below shows this.", "Spread across many businesses, or use an index fund. Most people do well with index funds.", "Review once a year or after results. Sell when the business story breaks, not just because the price dipped."]),
  ("Risks", ["Paying too much for a good company, stocks that look cheap for a reason (value traps), and falls of 30% to 50% along the way.", "Only invest money you will not need for at least 5 years."]),
  ("Common mistakes", ["Following tips, selling in a panic, and owning too few or too many stocks."])],
 "F&O & scalping": [
  ("Futures and options (F&O)", ["Futures are contracts to buy or sell at a set date and price, traded with margin, which magnifies both gains and losses.", "Options give the right, not the duty, to buy or sell. Buyers pay a premium and can lose all of it. Sellers can lose far more than the premium.", "Key ideas: lot size, expiry date, time decay (the option loses value as expiry nears), implied volatility, and margin requirements.", "SEBI found that about 91% of individual F&O traders lost money in FY2024-25. Gains are usually treated as business income for tax, so talk to a tax professional."]),
  ("Scalping", ["Very short trades lasting seconds to minutes, for small profits, many times a day. It needs very fast execution, tight spreads and very low costs. For most retail traders, brokerage and slippage use up the edge."]),
  ("If you still want to learn", ["Practise on paper first. Start with positions where the maximum loss is known in advance, size them so one loss is small, and never sell uncovered options without understanding the unlimited risk and margin calls.", "This app does not produce F&O or scalping signals, because free delayed data cannot support them."])],
}
