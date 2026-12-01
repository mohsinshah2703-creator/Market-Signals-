import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import backtest
import data
import signals
from watchlists import WATCHLISTS

st.set_page_config(page_title="Market Signals", page_icon="📈", layout="wide")

COL = {"Buy": "#0a9b52", "Hold": "#f59e0b", "Sell": "#e11d2e"}
ICON = {"good": "🟢", "bad": "🔴", "neutral": "🔵"}
st.markdown("""<style>
.badge{display:inline-block;font-size:2rem;font-weight:700;padding:.35rem 1.2rem;border-radius:10px}
.gauge{display:flex;height:12px;border-radius:6px;position:relative;margin-top:14px}
.gauge i{display:block;height:100%}
.gauge b{position:absolute;top:-5px;width:4px;height:22px;background:#111;border-radius:2px;box-shadow:0 0 0 2px #fff;transform:translateX(-2px)}
.bar{display:grid;grid-template-columns:130px 1fr 40px;gap:10px;align-items:center;margin:8px 0}
.track{height:10px;background:rgba(128,128,128,.2);border-radius:5px;overflow:hidden}.track i{display:block;height:100%}
</style>""", unsafe_allow_html=True)


# ---- cached data loaders (Yahoo Finance) ----
@st.cache_data(ttl=900, show_spinner=False)
def load_history(t, period="5y"):
    return data.fetch_history(t, period)

@st.cache_data(ttl=3600, show_spinner=False)
def load_info(t):
    return data.fetch_info(t)

@st.cache_data(ttl=1800, show_spinner=False)
def load_news(t):
    return data.fetch_headlines(t)

def analyse(t, full=True):
    hist = load_history(t)
    bsym, bname = data.benchmark_for(t)
    try:
        bench = load_history(bsym, "2y")
    except Exception:
        bench = None
    info, news = (load_info(t), load_news(t)) if full else ({}, [])
    return signals.analyze(hist, info, news, bench, bname), hist


# ---- sidebar ----
st.sidebar.title("📈 Market Signals")
market = st.sidebar.radio("Market", list(WATCHLISTS))
names = list(WATCHLISTS[market])
pick = st.sidebar.selectbox("Stock or index", names)
custom = st.sidebar.text_input("Or type any Yahoo Finance symbol", placeholder="e.g. WIPRO.NS, TSLA, 0941.HK").strip().upper()
ticker = custom or WATCHLISTS[market][pick]
display = custom or pick
if st.sidebar.button("Refresh data"):
    st.cache_data.clear()
st.sidebar.caption("Data from Yahoo Finance, which can be delayed by 15 minutes or more. Decision support only, not investment advice.")

tab1, tab2, tab3, tab4 = st.tabs(["Analysis", "Screener", "Backtest", "How it works"])

# ---- Analysis ----
with tab1:
    try:
        with st.spinner("Fetching live data..."):
            res, hist = analyse(ticker)
    except Exception as e:
        st.error(f"Could not analyse {ticker}: {e}")
        res = None
    if res:
        cur = data.currency_symbol(ticker)
        h1, h2 = st.columns([3, 1])
        h1.header(display)
        h1.caption(f"{ticker} · market backdrop: {data.benchmark_for(ticker)[1]}")
        h2.metric("Last close", f"{cur}{res['last']:,.2f}", f"{res['chg'] * 100:+.2f}%")

        v1, v2 = st.columns([1, 3])
        lab = res["label"]
        fg = "#2b1d00" if lab == "Hold" else "#fff"
        v1.markdown(f'<span class="badge" style="background:{COL[lab]};color:{fg}">{lab}</span>', unsafe_allow_html=True)
        v1.caption(f"Combined score {res['total']} out of 100")
        v2.markdown(f'<div class="gauge"><i style="width:45%;background:{COL["Sell"]};border-radius:6px 0 0 6px"></i>'
                    f'<i style="width:23%;background:{COL["Hold"]}"></i><i style="width:32%;background:{COL["Buy"]};border-radius:0 6px 6px 0"></i>'
                    f'<b style="left:{res["total"]}%"></b></div>', unsafe_allow_html=True)
        v2.caption("Sell below 45 · Hold 45 to 67 · Buy 68 and above")

        rng = st.radio("Range", ["3M", "6M", "1Y", "3Y"], index=1, horizontal=True)
        n = {"3M": 63, "6M": 126, "1Y": 252, "3Y": 756}[rng]
        ind = res["ind"].tail(n)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=ind.index, y=ind["close"], name="Price", line=dict(color="#1d4ed8", width=2.5)))
        fig.add_trace(go.Scatter(x=ind.index, y=ind["sma50"], name="50-day avg", line=dict(color="#f08c00", width=2)))
        fig.add_trace(go.Scatter(x=ind.index, y=ind["sma200"], name="200-day avg", line=dict(color="#8b2fe8", width=2)))
        fig.update_layout(height=420, margin=dict(l=0, r=0, t=10, b=0), hovermode="x unified",
                          legend=dict(orientation="h", y=1.08))
        st.plotly_chart(fig)

        c1, c2 = st.columns(2)
        with c1:
            st.subheader("Score breakdown")
            for k, w in signals.WEIGHTS.items():
                v = res["parts"][k]
                if v is None:
                    st.markdown(f'<div class="bar"><span>{k} <small>{int(w * 100)}%</small></span><span class="track"></span><b>n/a</b></div>', unsafe_allow_html=True)
                else:
                    c = COL["Buy"] if v >= 68 else COL["Hold"] if v >= 45 else COL["Sell"]
                    st.markdown(f'<div class="bar"><span>{k} <small>{int(w * 100)}%</small></span><div class="track"><i style="width:{v}%;background:{c}"></i></div><b>{v}</b></div>', unsafe_allow_html=True)
            if res["missing"]:
                st.caption("No data for: " + ", ".join(res["missing"]) + ". Their weight is shared across the other parts.")
        with c2:
            st.subheader("Why this score")
            for r in res["reasons"]:
                st.markdown(f"{ICON[r['tone']]} {r['text']}")

        st.subheader("Indicators")
        x = res["ind"].iloc[-1]
        m = st.columns(6)
        m[0].metric("RSI (14)", f"{x.rsi:.0f}")
        m[1].metric("50-day avg", f"{cur}{x.sma50:,.2f}")
        m[2].metric("200-day avg", f"{cur}{x.sma200:,.2f}")
        m[3].metric("MACD histogram", f"{x.macd_hist:+.2f}")
        m[4].metric("Volume vs 50-day", "n/a" if pd.isna(x.vol_ratio) else f"{x.vol_ratio * 100:.0f}%")
        m[5].metric("3-month return", f"{res['ret3m'] * 100:+.1f}%")

# ---- Screener ----
with tab2:
    st.subheader(f"Scan the {market} watchlist")
    full = st.checkbox("Include fundamentals and news (slower, about 2 to 3 seconds per stock)", value=False)
    if st.button("Run scan"):
        rows, bar = [], st.progress(0.0)
        items = list(WATCHLISTS[market].items())
        for i, (nm, tk) in enumerate(items):
            try:
                r, _ = analyse(tk, full)
                rows.append({"Name": nm, "Symbol": tk, "Price": round(r["last"], 2), "Score": r["total"],
                             "Signal": {"Buy": "🟢 Buy", "Hold": "🟡 Hold", "Sell": "🔴 Sell"}[r["label"]],
                             "Technical": r["parts"]["Technical"], "Fundamental": r["parts"]["Fundamental"],
                             "Sentiment": r["parts"]["Sentiment"], "Macro": r["parts"]["Macro"],
                             "3M return %": round(r["ret3m"] * 100, 1)})
            except Exception as e:
                st.warning(f"Skipped {nm} ({tk}): {e}")
            bar.progress((i + 1) / len(items))
        bar.empty()
        st.session_state["scan"] = pd.DataFrame(rows).sort_values("Score", ascending=False) if rows else None
    if st.session_state.get("scan") is not None:
        st.dataframe(st.session_state["scan"], hide_index=True,
                     column_config={"Score": st.column_config.ProgressColumn("Score", min_value=0, max_value=100, format="%d")})
    else:
        st.info("Press Run scan to rank every stock in this market's watchlist by score. Edit watchlists.py to change the list.")

# ---- Backtest ----
with tab3:
    st.subheader(f"Backtest: {display}")
    st.caption("Tests only the technical score, because free sources do not give past fundamentals or news. Buys the day after the score reaches the buy level and sells the day after it drops below the exit level.")
    b1, b2, b3 = st.columns(3)
    buy_at = b1.slider("Buy when score is at least", 50, 90, 60)
    exit_below = b2.slider("Sell when score falls below", 20, 70, 50)
    cost = b3.slider("Cost per trade (basis points)", 0, 50, 10, help="10 means 0.10% per trade for brokerage, taxes and slippage.")
    if st.button("Run backtest"):
        try:
            bt = backtest.run_backtest(load_history(ticker, "10y"), buy_at, exit_below, cost)
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=bt["equity"].index, y=bt["equity"]["Strategy"], name="Strategy", line=dict(color="#0a9b52", width=2.5)))
            fig.add_trace(go.Scatter(x=bt["equity"].index, y=bt["equity"]["Buy & hold"], name="Buy & hold", line=dict(color="#8b2fe8", width=2)))
            fig.update_layout(height=380, margin=dict(l=0, r=0, t=10, b=0), hovermode="x unified", yaxis_title="Growth of 1 unit")
            st.plotly_chart(fig)
            st.caption(f"{bt['trades']} trades, invested {bt['time_in_market'] * 100:.0f}% of the time.")
            st.dataframe(bt["table"])
            st.warning("Past results do not predict the future. A strategy that wins in the first half and loses in the second half is not reliable. Test several stocks and periods before trusting any rule.")
        except Exception as e:
            st.error(f"Backtest failed: {e}")

# ---- How it works ----
with tab4:
    st.markdown("""
**Four parts make the score (0 to 100):**
- **Technical (30%)**: trend (price vs 50 and 200-day averages), RSI, MACD momentum, volume.
- **Fundamental (30%)**: growth, P/E, debt to equity and return on equity from Yahoo Finance. Not available for indices.
- **Sentiment (20%)**: recent headlines scored with a simple word list. This is crude, so treat it as a hint only.
- **Macro (20%)**: how healthy the stock's home market is, measured on its main index (trend, 3-month return, volatility).

If a part has no data, its weight is shared across the others. The label is **Buy** at 68 or more, **Hold** from 45 to 67, **Sell** below 45. These weights and thresholds are starting points, not proven values.

**Limits you should know:** no model predicts the market with 99% accuracy or anything close to it. Yahoo data can be delayed or wrong. Bank debt ratios look high by nature. In India, sharing paid buy/sell advice with others requires SEBI registration; personal use is fine. Always test with paper trading before using real money.
""")
