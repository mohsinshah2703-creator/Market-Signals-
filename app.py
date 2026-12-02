import html
import time
from datetime import datetime, timezone

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

import backtest
import data
import signals
import styles
import trader
from watchlists import WATCHLISTS

st.set_page_config(page_title="Market Signals", page_icon="📈", layout="wide", initial_sidebar_state="collapsed")

BLUE, GREEN, AMBER, RED = "#2563eb", "#16a34a", "#f59e0b", "#dc2626"
COL = {"Buy": GREEN, "Hold": AMBER, "Sell": RED}
TXT = {"Buy": "#fff", "Hold": "#3b2a00", "Sell": "#fff"}
DOT = {"good": GREEN, "bad": RED, "neutral": BLUE}
SUMMARY = {"Buy": "Most signals are positive.", "Hold": "Mixed signals, no clear edge.", "Sell": "Most signals are negative."}
esc = html.escape


def fmt_big(x, cur, india):
    if x is None or pd.isna(x):
        return "n/a"
    if india:
        if x >= 1e12:
            return f"{cur}{x / 1e12:,.2f} lakh crore"
        if x >= 1e7:
            return f"{cur}{x / 1e7:,.0f} crore"
        return f"{cur}{x:,.0f}"
    for div, tag in [(1e12, "T"), (1e9, "B"), (1e6, "M")]:
        if x >= div:
            return f"{cur}{x / div:,.2f}{tag}"
    return f"{cur}{x:,.0f}"


def num(x, f="{:,.2f}", suffix=""):
    return "n/a" if x is None or pd.isna(x) else f.format(x) + suffix


st.markdown("""<style>
#MainMenu,footer{visibility:hidden}
.block-container{padding-top:1.2rem;max-width:1150px}
.hero{background:linear-gradient(120deg,#1e3a8a,#2563eb 55%,#0ea5e9);color:#fff;padding:24px 26px;border-radius:18px;margin-bottom:16px}
.hero .t{font-size:1.9rem;font-weight:800;line-height:1.2;color:#fff}.hero .s{margin-top:6px;opacity:.92;color:#fff}
.card{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:16px 18px;box-shadow:0 1px 3px rgba(15,23,42,.07);color:#0f172a;margin-bottom:12px}
.pulse{display:flex;gap:12px;overflow-x:auto}.pulse .card{flex:1;min-width:200px}
.card .h{font-weight:700;font-size:1.05rem;margin-bottom:8px;color:#0f172a}
.muted{color:#64748b;font-size:.85rem}.big{font-size:1.6rem;font-weight:800;color:#0f172a}.name{font-size:1.5rem;font-weight:800;color:#0f172a}
.up{color:#16a34a;font-weight:600}.dn{color:#dc2626;font-weight:600}
.row{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:flex-start}
.verdict{display:flex;align-items:center;gap:14px;margin:14px 0 2px;color:#0f172a}
.badge{display:inline-block;font-size:1.7rem;font-weight:800;padding:6px 20px;border-radius:12px}
.gauge{display:flex;height:12px;border-radius:6px;position:relative;margin-top:20px}.gauge i{display:block;height:100%}
.gauge b{position:absolute;top:-5px;width:4px;height:22px;background:#0f172a;border-radius:2px;box-shadow:0 0 0 2px #fff;transform:translateX(-2px)}
.gl{display:flex;justify-content:space-between;font-size:.78rem;color:#64748b;margin-top:6px}
.bar{display:grid;grid-template-columns:120px 1fr 36px;gap:10px;align-items:center;margin:10px 0;color:#0f172a}
.track{height:10px;background:#e8edf3;border-radius:5px;overflow:hidden}.track i{display:block;height:100%;border-radius:5px}
.reason{display:flex;gap:10px;padding:8px 0;border-top:1px solid #eef2f7;color:#0f172a}.reason:first-of-type{border-top:0}
.dot{flex:none;width:10px;height:10px;border-radius:50%;margin-top:7px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.stat{background:#f8fafc;border:1px solid #e2e8f0;border-radius:12px;padding:10px 12px}.stat small{display:block;color:#64748b;font-size:.78rem}.stat b{font-size:1.05rem;color:#0f172a}
.foot{color:#64748b;font-size:.8rem;margin:10px 0 24px}
.stButton>button{border-radius:10px;font-weight:600}
.stTabs [data-baseweb="tab-list"]{gap:6px}.stTabs [data-baseweb="tab"]{font-weight:600}
</style>""", unsafe_allow_html=True)


# ---------- data loaders (cached) ----------
@st.cache_data(ttl=900, show_spinner=False)
def load_history(t, period="5y"):
    return data.fetch_history(t, period)

@st.cache_data(ttl=3600, show_spinner=False)
def load_info(t):
    return data.fetch_info(t)

@st.cache_data(ttl=120, show_spinner=False)
def load_intraday(t):
    return data.fetch_intraday(t)

@st.cache_data(ttl=60, show_spinner=False)
def load_candles(t, iv):
    return data.fetch_candles(t, iv)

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


TONE = {"good": GREEN, "neutral": AMBER, "bad": RED}


def guide_block(name):
    with st.expander(f"How {name} works (read this first)"):
        for head, items in styles.GUIDE[name]:
            st.markdown(f"**{head}**")
            for it in items:
                st.markdown(f"- {it}")


def check_card(r, name):
    fg = "#3b2a00" if r["tone"] == "neutral" else "#fff"
    rows = "".join(f'<div class="reason"><span class="dot" style="background:{DOT[c["tone"]]}"></span><span>{esc(c["text"])}</span></div>' for c in r["checks"])
    st.markdown(f'<div class="card"><div class="muted">Setup check for {esc(display)} · {name}</div><div class="verdict"><span class="badge" style="background:{TONE[r["tone"]]};color:{fg};font-size:1.25rem">{esc(r["verdict"])}</span></div>{rows}</div>', unsafe_allow_html=True)


def plan_block(r, cur, key, leverage=False):
    p = r["plan"]
    if not p:
        st.markdown('<div class="card"><div class="h">Trade plan</div><div class="muted">No plan is shown because there is no clear setup right now. Waiting is a valid decision.</div></div>', unsafe_allow_html=True)
        return
    per = abs(p["entry"] - p["stop"])
    items = [("Side", p["side"].capitalize()), ("Entry", f"{cur}{p['entry']:,.2f}"), ("Stop-loss", f"{cur}{p['stop']:,.2f}"),
             ("Target", f"{cur}{p['target']:,.2f}"), ("Reward vs risk", f"{p['rr']:.0f} to 1"), ("Risk per share", f"{cur}{per:,.2f}")]
    grid = "".join(f'<div class="stat"><small>{a}</small><b>{b}</b></div>' for a, b in items)
    st.markdown(f'<div class="card"><div class="h">Example trade plan (to study, not to copy)</div><div class="grid">{grid}</div><div class="muted" style="margin-top:8px">{esc(p["note"])}</div></div>', unsafe_allow_html=True)
    cols = st.columns(4 if leverage else 3)
    cap = cols[0].number_input("Your capital", 1000.0, 1e10, 100000.0, 10000.0, key=f"{key}_cap")
    rk = cols[1].number_input("Risk per trade (%)", 0.1, 5.0, 1.0, 0.1, key=f"{key}_risk")
    cost = cols[2].number_input("Round-trip cost (%)", 0.0, 2.0, 0.10, 0.01, key=f"{key}_cost")
    lev = cols[3].number_input("Leverage (times)", 1.0, 10.0, 1.0, 0.5, key=f"{key}_lev") if leverage else 1.0
    try:
        z = styles.size_position(cap, rk, p["entry"], p["stop"], p["target"], cost, lev)
    except ValueError as e:
        st.warning(str(e))
        return
    m = st.columns(4)
    m[0].metric("Shares to trade", f"{z['qty']:,}")
    m[1].metric("Position value", f"{cur}{z['value']:,.0f}")
    m[2].metric("Loss if stop-loss hits", f"{cur}{z['loss_at_stop']:,.0f}")
    m[3].metric("Gain if target hits", f"{cur}{z['gain_at_target']:,.0f}")
    if z["qty"] == 0:
        st.warning("With this stop-loss and risk limit, even 1 share risks more than you allowed. Lower the risk, add capital or pick another stock.")


def today_view(ticker, display):
    try:
        with st.spinner("Fetching today's trading..."):
            ds = data.day_summary(load_intraday(ticker), load_history(ticker))
    except Exception as e:
        st.info(f"Today's trading is not available for {ticker}: {e}")
        ds = None
    if ds:
        cur = trader.commodity_cur(ticker) if ticker.endswith("=F") else data.currency_symbol(ticker)
        up = ds["change"] >= 0
        story = "".join(f'<div class="reason"><span class="dot" style="background:{DOT[t]}"></span><span>{esc(x)}</span></div>' for t, x in ds["story"])
        st.markdown(
            f'<div class="card"><div class="row"><div><div class="muted">{esc(display)} · session of {ds["date"].strftime("%d %b %Y")}, last update {ds["last_time"].strftime("%H:%M")} (exchange time)</div>'
            f'<div class="big">{cur}{ds["last"]:,.2f}</div></div><div style="text-align:right"><div class="name {"up" if up else "dn"}">{ds["change_pct"] * 100:+.2f}%</div>'
            f'<div class="{"up" if up else "dn"}">{ds["change"]:+,.2f} vs previous close</div></div></div>{story}</div>', unsafe_allow_html=True)
        sess = ds["session"]
        vol_ok = "Volume" in sess and sess["Volume"].fillna(0).sum() > 0
        fig = make_subplots(rows=2 if vol_ok else 1, cols=1, shared_xaxes=True, vertical_spacing=0.04, row_heights=[0.75, 0.25] if vol_ok else [1])
        fig.add_trace(go.Scatter(x=sess.index, y=sess["Close"], name="Price", line=dict(color=GREEN if up else RED, width=2.5)), row=1, col=1)
        fig.add_hline(y=ds["prev"], line_dash="dash", line_color="#94a3b8", annotation_text="Previous close", row=1, col=1)
        if vol_ok:
            fig.add_trace(go.Bar(x=sess.index, y=sess["Volume"], name="Volume", marker_color="#94a3b8"), row=2, col=1)
        fig.update_layout(template="plotly_white", height=430, margin=dict(l=0, r=0, t=10, b=0), hovermode="x unified", showlegend=False,
                          paper_bgcolor="white", plot_bgcolor="white")
        st.plotly_chart(fig, config={"displayModeBar": False})
        gt = [("Open", f"{cur}{ds['open']:,.2f}"), ("Previous close", f"{cur}{ds['prev']:,.2f}"), ("Day high", f"{cur}{ds['high']:,.2f}"),
              ("Day low", f"{cur}{ds['low']:,.2f}"), ("Gap at open", f"{ds['gap_pct'] * 100:+.2f}%"), ("Day range", f"{ds['range_pct'] * 100:.2f}%"),
              ("Position in day range", f"{ds['pos'] * 100:.0f}%"), ("Volume today", num(ds["volume"] if ds["volume"] > 0 else None, "{:,.0f}")),
              ("Volume vs 20-day avg", num(ds["vol_ratio"] * 100 if not pd.isna(ds["vol_ratio"]) else None, "{:.0f}", "%"))]
        grid = "".join(f'<div class="stat"><small>{a}</small><b>{b}</b></div>' for a, b in gt)
        st.markdown(f'<div class="card"><div class="h">Today in numbers</div><div class="grid">{grid}</div></div>', unsafe_allow_html=True)
        st.caption("Intraday data can be delayed by 15 minutes or more. When the market is closed, this shows the latest completed session. Press Refresh to reload.")


# ---------- trade signals (stocks and commodities) ----------
def footer():
    st.markdown(f'<div class="foot">Data from Yahoo Finance, possibly delayed by 15 minutes or more. Page loaded {datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M")} UTC. For learning and decision support only. Not investment advice.</div>', unsafe_allow_html=True)


def maybe_refresh():
    if st.session_state.get("auto_refresh"):
        time.sleep(60)
        st.rerun()


def simple_candles(df, n, smas=(50, 200)):
    view = df.tail(n)
    fig = go.Figure(go.Candlestick(x=view.index, open=view["Open"], high=view["High"], low=view["Low"], close=view["Close"], name="Candles",
                                   increasing_line_color=GREEN, decreasing_line_color=RED, increasing_fillcolor=GREEN, decreasing_fillcolor=RED))
    for k, colr in zip(smas, ["#f08c00", "#8b2fe8"]):
        sm = df["Close"].rolling(k).mean().tail(n)
        fig.add_trace(go.Scatter(x=sm.index, y=sm, name=f"{k}-candle avg", line=dict(color=colr, width=1.8)))
    fig.update_xaxes(rangeslider_visible=False, rangebreaks=[dict(bounds=["sat", "mon"])])
    fig.update_layout(template="plotly_white", height=430, margin=dict(l=0, r=0, t=10, b=0), hovermode="x unified", legend=dict(orientation="h", y=1.07),
                      paper_bgcolor="white", plot_bgcolor="white")
    st.plotly_chart(fig, config={"displayModeBar": False})


def candle_chart(r, view, mode):
    f = r["feat"].reindex(view.index)
    step = r["next_start"] - r["last_time"]
    vol_ok = "Volume" in view and view["Volume"].fillna(0).sum() > 0
    fig = make_subplots(rows=2 if vol_ok else 1, cols=1, shared_xaxes=True, vertical_spacing=0.03, row_heights=[0.78, 0.22] if vol_ok else [1])
    fig.add_trace(go.Candlestick(x=view.index, open=view["Open"], high=view["High"], low=view["Low"], close=view["Close"], name="Candles",
                                 increasing_line_color=GREEN, decreasing_line_color=RED, increasing_fillcolor=GREEN, decreasing_fillcolor=RED), row=1, col=1)
    fig.add_trace(go.Scatter(x=view.index, y=f["ema9"], name="9-candle avg", line=dict(color="#f08c00", width=1.5)), row=1, col=1)
    fig.add_trace(go.Scatter(x=view.index, y=f["ema21"], name="21-candle avg", line=dict(color="#8b2fe8", width=1.5)), row=1, col=1)
    if r["ref_name"] == "VWAP":
        fig.add_trace(go.Scatter(x=view.index, y=f["ref"], name="VWAP", line=dict(color=BLUE, width=1.8, dash="dot")), row=1, col=1)
    for typ, sym, colr in [("BUY", "triangle-up", GREEN), ("SELL", "triangle-down", RED)]:
        pts = [m for m in r["markers"] if m["type"] == typ and m["time"] in view.index]
        if pts:
            fig.add_trace(go.Scatter(x=[m["time"] for m in pts], y=[m["price"] for m in pts], mode="markers", name=typ.capitalize() + " signal",
                                     marker=dict(symbol=sym, size=13, color=colr, line=dict(color="white", width=1))), row=1, col=1)
    p = r["plan"]
    if p:
        for lab, key, colr, dash in [("Entry", "entry", BLUE, "dot"), ("Stop", "stop", RED, "dash"), ("Target", "target", GREEN, "dash")]:
            fig.add_hline(y=p[key], line_color=colr, line_dash=dash, annotation_text=f"{lab} {p[key]:,.2f}", annotation_position="top left", row=1, col=1)
    dcol = {"Up": GREEN, "Down": RED}.get(r["direction"], "#94a3b8")
    fig.add_vrect(x0=r["next_start"], x1=r["next_start"] + step, fillcolor=dcol, opacity=0.18, line_width=0,
                  annotation_text=f"Next: {r['direction']}", annotation_position="top left", row=1, col=1)
    if vol_ok:
        fig.add_trace(go.Bar(x=view.index, y=view["Volume"], name="Volume", marker_color=np.where(view["Close"] >= view["Open"], GREEN, RED).tolist(), opacity=0.5), row=2, col=1)
    fig.update_xaxes(rangeslider_visible=False, range=[view.index[0] - step, r["next_start"] + step * 3])
    if mode != "intraday":
        fig.update_xaxes(rangebreaks=[dict(bounds=["sat", "mon"])])
    fig.update_layout(template="plotly_white", height=540, margin=dict(l=0, r=0, t=10, b=0), hovermode="x unified", legend=dict(orientation="h", y=1.05),
                      paper_bgcolor="white", plot_bgcolor="white")
    st.plotly_chart(fig, config={"displayModeBar": False})


def signal_view(r, view, mode, cur, key, leverage=False):
    ACT = {"BUY": (GREEN, "#fff", "BUY"), "SELL": (RED, "#fff", "SELL"), "WAIT": (AMBER, "#3b2a00", "WAIT")}
    colr, fg, word = ACT[r["action"]]
    head = {"BUY": "Momentum, trend and volume lean up, and this pattern has worked on this instrument before.",
            "SELL": "Momentum, trend and volume lean down, and this pattern has worked on this instrument before. Sell means exit if you own it, or short-sell if your account and style allow it.",
            "WAIT": "Signals are mixed, or this pattern has not been reliable here. Waiting is a position too."}[r["action"]]
    tf = (lambda t: t.strftime("%H:%M")) if mode == "intraday" else (lambda t: t.strftime("%d %b %Y"))
    if r["direction"] == "Sideways":
        stats = "Signals are balanced, so neither direction has an edge."
    elif np.isnan(r["rate"]):
        stats = "There are no past examples of this pattern on this instrument."
    else:
        stats = f"In the past, when the signal looked like this, the {r['horizon']} moved the same way {r['rate'] * 100:.0f}% of the time ({r['n']} cases, coin-flip baseline {r['base'] * 100:.0f}%)."
    if r["direction"] == "No clear edge":
        stats = f"The signals lean {r['raw_direction'].lower()}, but this pattern has not worked well on this instrument. " + stats
    dcol = {"Up": GREEN, "Down": RED}.get(r["direction"], AMBER)
    arrow = {"Up": "▲", "Down": "▼"}.get(r["direction"], "◆")
    a, b = st.columns(2)
    a.markdown(f'<div class="card"><div class="muted">Decision after the candle that started at {tf(r["last_time"])} (last price {cur}{r["last"]:,.2f})</div>'
               f'<div class="verdict"><span class="badge" style="background:{colr};color:{fg}">{word}</span></div><div>{esc(head)}</div></div>', unsafe_allow_html=True)
    b.markdown(f'<div class="card"><div class="muted">Outlook for the {r["horizon"]}, starting {tf(r["next_start"])}</div>'
               f'<div class="big" style="color:{dcol}">{arrow} {r["direction"]}</div><div class="muted">Confidence: {r["confidence"]} · score {r["score"]:+.2f} (from -1 to +1)</div>'
               f'<div style="margin-top:6px">{esc(stats)}</div></div>', unsafe_allow_html=True)
    h1, h2 = st.columns(2)
    for col, lab, k in [(h1, "If you already own it (long)", "long"), (h2, "If you are already short", "short")]:
        hv = r["hold"][k]
        hc = GREEN if hv["action"] == "HOLD" else RED
        col.markdown(f'<div class="card"><div class="muted">{lab}</div><div class="name" style="color:{hc}">{hv["action"]}</div><div>{esc(hv["text"])}</div></div>', unsafe_allow_html=True)
    if r["actual"]:
        ac = r["actual"]
        call = r["direction"] if r["direction"] in ("Up", "Down") else None
        verdict = "no directional call was made" if call is None else ("the call was RIGHT" if call == ac["dir"] else "the call was WRONG")
        st.markdown(f'<div class="card" style="border-color:#bfdbfe"><div class="h">What actually happened</div>The candle starting {tf(ac["time"])} opened at {cur}{ac["open"]:,.2f} and closed at {cur}{ac["close"]:,.2f}, so it closed <b>{ac["dir"]}</b> compared with the previous close. In this replay, {verdict}.</div>', unsafe_allow_html=True)
    candle_chart(r, view, mode)
    plan_block({"plan": r["plan"]}, cur, key, leverage)
    why = "".join(f'<div class="reason"><span class="dot" style="background:{DOT[x["tone"]]}"></span><span>{esc(x["text"])}</span></div>' for x in r["reasons"])
    st.markdown(f'<div class="card"><div class="h">Why this signal</div>{why}<div class="muted" style="margin-top:8px">Candle markers on the chart show where this rule would have flagged buy or sell earlier. Many past signals still lost money, so use a stop-loss.</div></div>', unsafe_allow_html=True)


def mode_panel(ticker, display, cur, mode, kind, key):
    if mode == "intraday":
        c1, c2 = st.columns(2)
        iv = c1.selectbox("Candle size", ["5m", "15m", "1m"], key=f"{key}_iv")
        minutes = trader.MINUTES[iv]
        try:
            df, now = load_candles(ticker, iv)
        except Exception as e:
            st.info(f"Intraday candles are not available for {ticker}: {e}")
            return
        stock = kind == "stock"
        sess = df[df.index.normalize() == df.index[-1].normalize()] if stock else df.tail(120)
        lab = (lambda t: t.strftime("%H:%M")) if stock else (lambda t: t.strftime("%d %b %H:%M"))
        opts = {lab(t): t for t in sess.index[1:]}
        pick_t = c2.selectbox("Analyse as of (the candle about to start)", ["Latest"] + list(opts)[::-1], key=f"{key}_asof",
                              help="Choose a time such as 10:40 to see what this page would have said just before that candle began, and what really happened.")
        cut = opts.get(pick_t)
        step = pd.Timedelta(minutes=minutes)
        late = (now - (df.index[-1] + step)).total_seconds() / 60
        if cut is None:
            if late > 45:
                st.caption(f"The market looks closed. Showing the last session ending {df.index[-1].strftime('%d %b %H:%M')}. Use 'Analyse as of' to replay any time.")
            elif late > 10:
                st.caption(f"Data is about {late:.0f} minutes behind the market. Confirm the price on your broker's live chart before acting.")
        try:
            r = trader.analyse(df, "intraday", minutes, cut=cut, session=stock, now=now)
        except Exception as e:
            st.info(str(e))
            return
        end = r["actual"]["time"] if r["actual"] else df.index[-1]
        view = sess.loc[:end]
        signal_view(r, view, mode, cur, key, leverage=stock)
        return
    daily = load_history(ticker)
    if mode == "swing":
        r = trader.analyse(daily, "swing")
        view = daily.tail(120)
    else:
        wk = trader.to_weekly(daily)
        r = trader.analyse(wk, "positional")
        view = wk.tail(104)
    st.caption("Daily candles are used for swing trades and weekly candles for positional trades. A new candle is complete only after the market closes.")
    signal_view(r, view, mode, cur, key)


def longterm_panel(ticker, display, cur):
    hist = load_history(ticker)
    ind = signals.add_indicators(hist)
    r_ = styles.longterm(hist, ind, load_info(ticker))
    word, colr, fg = {"good": ("ACCUMULATE IN PARTS", GREEN, "#fff"), "neutral": ("HOLD OR WAIT", AMBER, "#3b2a00"), "bad": ("AVOID FOR NOW", RED, "#fff")}[r_["tone"]]
    st.markdown(f'<div class="card"><div class="muted">Long-term view for {esc(display)}</div><div class="verdict"><span class="badge" style="background:{colr};color:{fg};font-size:1.4rem">{word}</span><b>{esc(r_["verdict"])}</b></div></div>', unsafe_allow_html=True)
    simple_candles(trader.to_weekly(hist), 156, (10, 40))
    check_card(r_, "Long-term")
    st.markdown('<div class="card"><div class="h">Tranche plan: buy in parts</div><div class="muted">Part 1 is bought now and each next part after a further fall. Only invest money you will not need for at least 5 years.</div></div>', unsafe_allow_html=True)
    t1, t2, t3 = st.columns(3)
    cap = t1.number_input("Money you want to invest", 1000.0, 1e10, 100000.0, 10000.0, key="lt_cap")
    parts = t2.slider("Number of parts", 2, 8, 4)
    step = t3.slider("Next part after a further fall of (%)", 2, 15, 5)
    st.dataframe(pd.DataFrame(styles.tranche_plan(cap, float(hist["Close"].iloc[-1]), parts, step / 100)), hide_index=True)


def trade_panel(ticker, display, cur, kind):
    st.markdown('<div class="card"><div class="h">Trade signals</div>Live buy, sell and hold guidance for each trading style, with candles and a bias for the next candle. The bias comes from a transparent score and from how often the same pattern worked on this instrument before. <b>No one can predict a candle with certainty.</b> Treat this as decision support and confirm on your broker\'s live chart.</div>', unsafe_allow_html=True)
    modes = ["Intraday", "Swing", "Positional"] + (["Long-term"] if kind == "stock" else [])
    sub = st.tabs(modes)
    for i, m in enumerate(modes):
        with sub[i]:
            try:
                if m == "Long-term":
                    longterm_panel(ticker, display, cur)
                else:
                    mode_panel(ticker, display, cur, m.lower(), kind, f"{kind}_{m[:2].lower()}")
            except Exception as e:
                st.info(f"This section is not available for {display} right now: {e}")


def commodities_view():
    g1, g2 = st.columns([1, 2])
    grp = g1.selectbox("Group", list(trader.COMMODITIES))
    nm = g2.selectbox("Commodity", list(trader.COMMODITIES[grp]))
    sym = trader.COMMODITIES[grp][nm]
    cur = trader.commodity_cur(sym)
    t = st.tabs(["Overview", "Trade signals", "Today", "About"])
    with t[0]:
        try:
            hist = load_history(sym)
            res = signals.analyze(hist)
        except Exception as e:
            st.error(f"Could not load {nm}: {e}")
            hist = res = None
        if res:
            cl = hist["Close"]
            yr = cl.tail(252)
            vol = cl.pct_change().dropna().tail(252).std() * np.sqrt(252) * 100
            why = "".join(f'<div class="reason"><span class="dot" style="background:{DOT[x["tone"]]}"></span><span>{esc(x["text"])}</span></div>' for x in res["reasons"])
            stats = [("1-year high", f"{cur}{yr.max():,.2f}"), ("1-year low", f"{cur}{yr.min():,.2f}"), ("3-month return", f"{res['ret3m'] * 100:+.1f}%"),
                     ("Yearly volatility", f"{vol:.0f}%"), ("RSI (14)", f"{res['ind']['rsi'].iloc[-1]:.0f}"), ("Quote unit", trader.UNIT[sym])]
            grid = "".join(f'<div class="stat"><small>{a}</small><b>{b}</b></div>' for a, b in stats)
            st.markdown(f'<div class="card"><div class="row"><div><div class="muted">{esc(sym)} · futures price {trader.UNIT[sym]}</div><div class="name">{esc(nm)}</div></div>'
                        f'<div style="text-align:right"><div class="big">{cur}{res["last"]:,.2f}</div><div class="{"up" if res["chg"] >= 0 else "dn"}">{res["chg"] * 100:+.2f}% today</div></div></div>'
                        f'<div class="verdict"><b>Trend score {res["parts"]["Technical"]} out of 100</b></div>{why}</div>', unsafe_allow_html=True)
            simple_candles(hist, 126)
            st.markdown(f'<div class="card"><div class="h">Key numbers</div><div class="grid">{grid}</div></div>', unsafe_allow_html=True)
    with t[1]:
        trade_panel(sym, nm, cur, "commodity")
    with t[2]:
        today_view(sym, nm)
    with t[3]:
        st.markdown(f'<div class="card"><div class="h">What moves {esc(nm)}</div>{esc(trader.DRIVERS[sym])}</div>', unsafe_allow_html=True)
        st.markdown("Prices here are for **futures** contracts, in US dollars (cents for farm products), from Yahoo Finance. Prices on India's MCX differ because of the rupee exchange rate, import duty, taxes and different contract sizes. Commodity futures are leveraged and can move fast, so losses can exceed what you first expect. For learning and decision support only.")

# ---------- header ----------
st.markdown('<div class="hero"><div class="t">📈 Market Signals</div><div class="s">Live analysis of India, US and China/Hong Kong markets. Clear Buy, Hold or Sell scores with the reasons behind them.</div></div>', unsafe_allow_html=True)

section = st.radio("Section", ["Stocks", "Commodities"], horizontal=True, label_visibility="collapsed")
st.checkbox("Auto-refresh every minute (keeps signals current while the market is open)", key="auto_refresh")
PULSE = [("Nifty 50", "^NSEI"), ("S&P 500", "^GSPC"), ("Hang Seng", "^HSI")] if section == "Stocks" else [("Gold", "GC=F"), ("Crude oil (WTI)", "CL=F"), ("Silver", "SI=F")]
pulse_html = ""
for nm, sym in PULSE:
    try:
        close = load_history(sym, "2y")["Close"]
        last, chg = close.iloc[-1], close.iloc[-1] / close.iloc[-2] - 1
        trend = "Above its 200-day average" if last > close.rolling(200).mean().iloc[-1] else "Below its 200-day average"
        pulse_html += f'<div class="card"><div class="muted">{nm}</div><div class="big">{trader.commodity_cur(sym) if sym.endswith('=F') else data.currency_symbol(sym)}{last:,.2f}</div><div class="{"up" if chg >= 0 else "dn"}">{chg * 100:+.2f}% today</div><div class="muted">{trend}</div></div>'
    except Exception:
        pulse_html += f'<div class="card"><div class="muted">{nm}</div><div class="muted">Data unavailable right now</div></div>'
st.markdown(f'<div class="pulse">{pulse_html}</div>', unsafe_allow_html=True)

if section == "Commodities":
    commodities_view()
    footer()
    maybe_refresh()
    st.stop()

s1, s2, s3, s4 = st.columns([1.2, 2, 2, 0.9])
market = s1.selectbox("Market", list(WATCHLISTS))
pick = s2.selectbox("Stock or index", list(WATCHLISTS[market]))
custom = s3.text_input("Or type any Yahoo Finance symbol", placeholder="e.g. WIPRO.NS, TSLA, 0941.HK").strip().upper()
s4.markdown("<div style='height:1.75rem'></div>", unsafe_allow_html=True)
if s4.button("Refresh"):
    st.cache_data.clear()
ticker = custom or WATCHLISTS[market][pick]
display = custom or pick

tabs = st.tabs(["Analysis", "Today", "Company", "Trade signals", "Screener", "Portfolio", "Backtest", "Guide"])

# ---------- Analysis ----------
with tabs[0]:
    try:
        with st.spinner("Fetching live data..."):
            res, hist = analyse(ticker)
    except Exception as e:
        st.error(f"Could not analyse {ticker}: {e}")
        res = None
    if res:
        cur, lab = data.currency_symbol(ticker), res["label"]
        good = sum(r["tone"] == "good" for r in res["reasons"])
        bad = sum(r["tone"] == "bad" for r in res["reasons"])
        st.markdown(
            f'<div class="card"><div class="row"><div><div class="muted">{esc(ticker)} · backdrop: {esc(data.benchmark_for(ticker)[1])}</div><div class="name">{esc(display)}</div></div>'
            f'<div style="text-align:right"><div class="big">{cur}{res["last"]:,.2f}</div><div class="{"up" if res["chg"] >= 0 else "dn"}">{res["chg"] * 100:+.2f}% today</div></div></div>'
            f'<div class="verdict"><span class="badge" style="background:{COL[lab]};color:{TXT[lab]}">{lab}</span><div><b>Score {res["total"]} out of 100</b><div class="muted">{SUMMARY[lab]} {good} positive and {bad} negative points.</div></div></div>'
            f'<div class="gauge"><i style="width:45%;background:{RED};border-radius:6px 0 0 6px"></i><i style="width:23%;background:{AMBER}"></i><i style="width:32%;background:{GREEN};border-radius:0 6px 6px 0"></i><b style="left:{res["total"]}%"></b></div>'
            f'<div class="gl"><span>Sell below 45</span><span>Hold 45 to 67</span><span>Buy 68 and above</span></div></div>', unsafe_allow_html=True)

        o1, o2 = st.columns(2)
        rng = o1.radio("Range", ["3M", "6M", "1Y", "3Y"], index=1, horizontal=True)
        style = o2.radio("Chart type", ["Line", "Candles"], horizontal=True)
        n = {"3M": 63, "6M": 126, "1Y": 252, "3Y": 756}[rng]
        d, ind = hist.tail(n), res["ind"].tail(n)
        vol_ok = "Volume" in d and d["Volume"].fillna(0).sum() > 0
        fig = make_subplots(rows=2 if vol_ok else 1, cols=1, shared_xaxes=True, vertical_spacing=0.04, row_heights=[0.76, 0.24] if vol_ok else [1])
        if style == "Candles" and {"Open", "High", "Low"} <= set(d.columns):
            fig.add_trace(go.Candlestick(x=d.index, open=d["Open"], high=d["High"], low=d["Low"], close=d["Close"], name="Price",
                                         increasing_line_color=GREEN, decreasing_line_color=RED), row=1, col=1)
        else:
            fig.add_trace(go.Scatter(x=ind.index, y=ind["close"], name="Price", line=dict(color=BLUE, width=2.5)), row=1, col=1)
        fig.add_trace(go.Scatter(x=ind.index, y=ind["sma50"], name="50-day avg", line=dict(color="#f08c00", width=2)), row=1, col=1)
        fig.add_trace(go.Scatter(x=ind.index, y=ind["sma200"], name="200-day avg", line=dict(color="#8b2fe8", width=2)), row=1, col=1)
        if vol_ok:
            fig.add_trace(go.Bar(x=d.index, y=d["Volume"], name="Volume", marker_color="#94a3b8"), row=2, col=1)
        fig.update_xaxes(rangeslider_visible=False)
        fig.update_layout(template="plotly_white", height=470, margin=dict(l=0, r=0, t=10, b=0), hovermode="x unified",
                          legend=dict(orientation="h", y=1.07), paper_bgcolor="white", plot_bgcolor="white")
        st.plotly_chart(fig, config={"displayModeBar": False})

        c1, c2 = st.columns(2)
        bars = ""
        for k, w in signals.WEIGHTS.items():
            v = res["parts"][k]
            if v is None:
                bars += f'<div class="bar"><span>{k} <small>{int(w * 100)}%</small></span><div class="track"></div><b>n/a</b></div>'
            else:
                color = GREEN if v >= 68 else AMBER if v >= 45 else RED
                bars += f'<div class="bar"><span>{k} <small>{int(w * 100)}%</small></span><div class="track"><i style="width:{v}%;background:{color}"></i></div><b>{v}</b></div>'
        note = f'<div class="muted">No data for {", ".join(res["missing"])}. Its weight is shared across the other parts.</div>' if res["missing"] else ""
        c1.markdown(f'<div class="card"><div class="h">Score breakdown</div>{bars}{note}</div>', unsafe_allow_html=True)
        why = "".join(f'<div class="reason"><span class="dot" style="background:{DOT[r["tone"]]}"></span><span>{esc(r["text"])}</span></div>' for r in res["reasons"])
        c2.markdown(f'<div class="card"><div class="h">Why this score</div>{why}</div>', unsafe_allow_html=True)

        x = res["ind"].iloc[-1]
        cl = res["ind"]["close"]
        yr = cl.tail(252)
        vol = cl.pct_change().dropna().tail(252).std() * np.sqrt(252) * 100
        mdd = (yr / yr.cummax() - 1).min() * 100
        pos = (cl.iloc[-1] - yr.min()) / (yr.max() - yr.min()) * 100 if yr.max() > yr.min() else 50
        risk = "Low" if vol < 20 else "Medium" if vol < 35 else "High"
        stats = [("RSI (14)", f"{x.rsi:.0f}"), ("50-day average", f"{cur}{x.sma50:,.2f}"), ("200-day average", f"{cur}{x.sma200:,.2f}"),
                 ("MACD histogram", f"{x.macd_hist:+.2f}"), ("Volume vs 50-day", "n/a" if pd.isna(x.vol_ratio) else f"{x.vol_ratio * 100:.0f}%"),
                 ("3-month return", f"{res['ret3m'] * 100:+.1f}%"), ("1-year high", f"{cur}{yr.max():,.2f}"), ("1-year low", f"{cur}{yr.min():,.2f}"),
                 ("Position in 1-year range", f"{pos:.0f}%"), ("Yearly volatility", f"{vol:.0f}%"), ("Worst drop in 1 year", f"{mdd:.0f}%"), ("Risk level", risk)]
        grid = "".join(f'<div class="stat"><small>{a}</small><b>{b}</b></div>' for a, b in stats)
        st.markdown(f'<div class="card"><div class="h">Key numbers</div><div class="grid">{grid}</div></div>', unsafe_allow_html=True)

# ---------- Today ----------
with tabs[1]:
    today_view(ticker, display)

# ---------- Company ----------
with tabs[2]:
    prof = data.company_profile(load_info(ticker))
    if not prof["has_profile"]:
        st.info("No company profile is available for this symbol. Indices such as the Nifty 50 have no single company behind them.")
    else:
        cur = data.currency_symbol(ticker)
        india = cur == "₹"
        site = prof["website"] if isinstance(prof["website"], str) and prof["website"].startswith("http") else None
        place = ", ".join(str(p) for p in [prof["city"], prof["state"], prof["country"]] if p)
        meta = " · ".join(esc(str(p)) for p in [prof["sector"], prof["industry"]] if p)
        emp = f'{prof["fullTimeEmployees"]:,} employees' if isinstance(prof["fullTimeEmployees"], (int, float)) else ""
        extra = " · ".join(x for x in [esc(place), esc(emp), (f'<a href="{esc(site)}" target="_blank" rel="noopener">Website</a>' if site else "")] if x)
        st.markdown(f'<div class="card"><div class="muted">{esc(ticker)} · {esc(str(prof["exchange"] or ""))}</div><div class="name">{esc(str(prof["longName"] or prof["shortName"] or display))}</div>'
                    f'<div style="margin-top:4px">{meta}</div><div class="muted" style="margin-top:4px">{extra}</div></div>', unsafe_allow_html=True)
        if prof["longBusinessSummary"]:
            st.markdown(f'<div class="card"><div class="h">About the company</div><div>{esc(str(prof["longBusinessSummary"]))}</div><div class="muted" style="margin-top:8px">Source: Yahoo Finance</div></div>', unsafe_allow_html=True)
        de = prof["debtToEquity"]
        facts = [("Market value", fmt_big(prof["marketCap"], cur, india)), ("Shares outstanding", fmt_big(prof["sharesOutstanding"], "", india)),
                 ("Shares available to trade", fmt_big(prof["floatShares"], "", india)), ("P/E (past year)", num(prof["trailingPE"], "{:.1f}")),
                 ("P/E (expected)", num(prof["forwardPE"], "{:.1f}")), ("Earnings per share", num(prof["trailingEps"], f"{cur}{{:,.2f}}")),
                 ("Dividend per share", num(prof["dividendRate"], f"{cur}{{:,.2f}}")), ("Price to book", num(prof["priceToBook"], "{:.2f}")),
                 ("Profit margin", num(prof["profitMargins"] * 100 if prof["profitMargins"] is not None else None, "{:.1f}", "%")),
                 ("Yearly revenue", fmt_big(prof["totalRevenue"], cur, india)), ("Debt to equity", num(de / 100 if de is not None else None, "{:.2f}")),
                 ("Return on equity", num(prof["returnOnEquity"] * 100 if prof["returnOnEquity"] is not None else None, "{:.1f}", "%")),
                 ("52-week high", num(prof["fiftyTwoWeekHigh"], f"{cur}{{:,.2f}}")), ("52-week low", num(prof["fiftyTwoWeekLow"], f"{cur}{{:,.2f}}")),
                 ("Beta (market sensitivity)", num(prof["beta"], "{:.2f}"))]
        grid = "".join(f'<div class="stat"><small>{a}</small><b>{esc(b)}</b></div>' for a, b in facts)
        st.markdown(f'<div class="card"><div class="h">Key facts</div><div class="grid">{grid}</div></div>', unsafe_allow_html=True)
        k1, k2 = st.columns(2)
        offs = [o for o in (prof["companyOfficers"] or []) if isinstance(o, dict) and o.get("name")][:5]
        k1.markdown('<div class="card"><div class="h">Key people</div>' + ("".join(f'<div class="reason"><span><b>{esc(str(o["name"]))}</b><div class="muted">{esc(str(o.get("title", "")))}</div></span></div>' for o in offs) or '<div class="muted">Not available</div>') + "</div>", unsafe_allow_html=True)
        news = load_news(ticker)
        k2.markdown('<div class="card"><div class="h">Latest headlines</div>' + ("".join(f'<div class="reason"><span>{esc(h)}</span></div>' for h in news[:6]) or '<div class="muted">No recent headlines</div>') + "</div>", unsafe_allow_html=True)

# ---------- Trade signals ----------
with tabs[3]:
    trade_panel(ticker, display, data.currency_symbol(ticker), "stock")

# ---------- Screener ----------
with tabs[4]:
    sm = st.selectbox("Market to scan", list(WATCHLISTS), index=list(WATCHLISTS).index(market), key="scan_market")
    full = st.checkbox("Include fundamentals and news (slower)", value=False)
    if st.button("Run scan"):
        rows, bar = [], st.progress(0.0)
        items = list(WATCHLISTS[sm].items())
        for i, (nm, tk) in enumerate(items):
            try:
                r, _ = analyse(tk, full)
                rows.append({"Name": nm, "Symbol": tk, "Price": round(r["last"], 2), "Score": r["total"], "Signal": r["label"],
                             "Technical": r["parts"]["Technical"], "Fundamental": r["parts"]["Fundamental"],
                             "Sentiment": r["parts"]["Sentiment"], "Macro": r["parts"]["Macro"], "3M return %": round(r["ret3m"] * 100, 1)})
            except Exception as e:
                st.warning(f"Skipped {nm} ({tk}): {e}")
            bar.progress((i + 1) / len(items))
        bar.empty()
        st.session_state["scan"] = pd.DataFrame(rows).sort_values("Score", ascending=False) if rows else None
    df = st.session_state.get("scan")
    if df is not None:
        top = st.columns(3)
        for col, (_, r) in zip(top, df.head(3).iterrows()):
            col.markdown(f'<div class="card"><div class="muted">{esc(str(r["Symbol"]))}</div><div class="name" style="font-size:1.1rem">{esc(str(r["Name"]))}</div>'
                         f'<div class="big">{r["Score"]}</div><span class="badge" style="font-size:.9rem;padding:2px 12px;background:{COL[r["Signal"]]};color:{TXT[r["Signal"]]}">{r["Signal"]}</span></div>', unsafe_allow_html=True)
        st.dataframe(df, hide_index=True, column_config={"Score": st.column_config.ProgressColumn("Score", min_value=0, max_value=100, format="%d")})
        st.download_button("Download results (CSV)", df.to_csv(index=False).encode(), "scan_results.csv", "text/csv")
    else:
        st.info("Press Run scan to rank every stock in this market's watchlist. Edit watchlists.py to change the list.")

# ---------- Portfolio ----------
with tabs[5]:
    st.subheader("My portfolio")
    st.caption("Enter what you own. Profit and loss use the latest close. Your entries are not saved on the server, so download the CSV to keep them.")
    if "holdings" not in st.session_state:
        st.session_state["holdings"] = pd.DataFrame({"Symbol": ["TCS.NS", "AAPL"], "Quantity": [10.0, 5.0], "Buy price": [3500.0, 170.0]})
        st.session_state["ver"] = 0
    up = st.file_uploader("Load saved holdings (CSV)", type="csv")
    if up is not None and st.session_state.get("loaded") != up.name:
        try:
            st.session_state["holdings"] = pd.read_csv(up)[["Symbol", "Quantity", "Buy price"]]
            st.session_state["loaded"] = up.name
            st.session_state["ver"] += 1
        except Exception:
            st.error("The CSV needs the columns Symbol, Quantity and Buy price.")
    edited = st.data_editor(st.session_state["holdings"], num_rows="dynamic", key=f"ed{st.session_state['ver']}",
                            column_config={"Symbol": st.column_config.TextColumn("Symbol", help="Yahoo Finance symbol, e.g. TCS.NS"),
                                           "Quantity": st.column_config.NumberColumn("Quantity", min_value=0.0),
                                           "Buy price": st.column_config.NumberColumn("Buy price", min_value=0.0)})
    rows = []
    for _, r in edited.dropna(subset=["Symbol"]).iterrows():
        sym = str(r["Symbol"]).strip().upper()
        q, bp = r["Quantity"], r["Buy price"]
        if not sym or pd.isna(q) or pd.isna(bp) or q <= 0 or bp <= 0:
            continue
        try:
            a, _ = analyse(sym, False)
        except Exception as e:
            st.warning(f"Skipped {sym}: {e}")
            continue
        cost, value = q * bp, q * a["last"]
        rows.append({"Symbol": sym, "Currency": data.currency_symbol(sym), "Quantity": q, "Buy price": bp, "Last price": round(a["last"], 2),
                     "Cost": round(cost, 2), "Value": round(value, 2), "Profit/Loss": round(value - cost, 2),
                     "Profit/Loss %": round((value / cost - 1) * 100, 1), "Signal": a["label"], "Score": a["total"]})
    if rows:
        pf = pd.DataFrame(rows)
        tot = pf.groupby("Currency")[["Cost", "Value"]].sum()
        mc = st.columns(max(len(tot), 1))
        for col, (cur_, t) in zip(mc, tot.iterrows()):
            col.metric(f"Total value ({cur_})", f"{cur_}{t['Value']:,.2f}", f"{(t['Value'] / t['Cost'] - 1) * 100:+.1f}% vs cost")
        st.dataframe(pf, hide_index=True)
        weak = pf[pf["Signal"] == "Sell"]["Symbol"].tolist()
        if weak:
            st.warning("These holdings currently score Sell: " + ", ".join(weak) + ". Review them, but remember a score is not advice.")
        st.caption("Signals here use technical and market data only, so they can differ from the Analysis tab. Totals are shown per currency because they are not converted.")
    else:
        st.info("Add at least one row with a symbol, quantity and buy price.")
    st.download_button("Download my holdings (CSV)", edited.to_csv(index=False).encode(), "my_holdings.csv", "text/csv")

# ---------- Backtest ----------
with tabs[6]:
    st.subheader(f"Backtest: {display}")
    st.caption("Tests only the technical score, because free sources do not give past fundamentals or news. It buys the day after the score reaches the buy level and sells the day after it falls below the exit level.")
    b1, b2, b3 = st.columns(3)
    buy_at = b1.slider("Buy when score is at least", 50, 90, 60)
    exit_below = b2.slider("Sell when score falls below", 20, 70, 50)
    cost = b3.slider("Cost per trade (basis points)", 0, 50, 10, help="10 means 0.10% per trade for brokerage, taxes and slippage.")
    if st.button("Run backtest"):
        try:
            bt = backtest.run_backtest(load_history(ticker, "10y"), buy_at, exit_below, cost)
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=bt["equity"].index, y=bt["equity"]["Strategy"], name="Strategy", line=dict(color=GREEN, width=2.5)))
            fig.add_trace(go.Scatter(x=bt["equity"].index, y=bt["equity"]["Buy & hold"], name="Buy & hold", line=dict(color="#8b2fe8", width=2)))
            fig.update_layout(template="plotly_white", height=380, margin=dict(l=0, r=0, t=10, b=0), hovermode="x unified", yaxis_title="Growth of 1 unit")
            st.plotly_chart(fig, config={"displayModeBar": False})
            st.caption(f"{bt['trades']} trades, invested {bt['time_in_market'] * 100:.0f}% of the time.")
            st.dataframe(bt["table"])
            st.warning("Past results do not predict the future. A rule that wins in one half of the period and loses in the other is not reliable. Test several stocks before trusting it.")
        except Exception as e:
            st.error(f"Backtest failed: {e}")

# ---------- Guide ----------
with tabs[7]:
    st.markdown("""
**How the score works (0 to 100)**
- **Technical (30%)**: price trend, RSI, MACD momentum and volume.
- **Fundamental (30%)**: growth, P/E, debt and return on equity. Not available for indices.
- **Sentiment (20%)**: recent headlines scored with a simple word list. Treat it as a hint only.
- **Macro (20%)**: how healthy the stock's home market is.

**Buy** is 68 or more, **Hold** is 45 to 67, **Sell** is below 45. These are starting values, not proven ones. If a part has no data, its weight is shared across the others.
""")
    with st.expander("What does RSI mean?"):
        st.write("RSI measures how fast the price has moved recently, on a scale of 0 to 100. Above 70 often means the price rose too fast and may pull back. Below 30 often means it fell too fast and may bounce.")
    with st.expander("What are the 50-day and 200-day averages?"):
        st.write("They are the average closing price over the last 50 and 200 trading days. A price above the 200-day average suggests a long-term uptrend. When the 50-day average is above the 200-day average, the trend is usually healthy.")
    with st.expander("What is MACD?"):
        st.write("MACD compares a short-term and a long-term average to show momentum. A positive histogram means momentum is building upward. A negative one means it is fading.")
    with st.expander("What is P/E?"):
        st.write("P/E is the share price divided by the yearly profit per share. A high P/E means investors pay a lot for each rupee or dollar of profit. A negative or missing P/E usually means the company is not profitable.")
    with st.expander("What does the risk level mean?"):
        st.write("It comes from yearly volatility, which is how much the price swings. Under 20% is Low, 20% to 35% is Medium and above 35% is High. A higher swing means bigger possible gains and bigger possible losses.")
    with st.expander("What do open, high, low and previous close mean?"):
        st.write("Previous close is yesterday's last price. Open is the first price today. Day high and day low are the highest and lowest prices so far today. A stock that opens far above or below the previous close has a gap, usually caused by overnight news.")
    with st.expander("What are market value and shares outstanding?"):
        st.write("Shares outstanding is how many shares the company has issued. Market value (market cap) is the share price times that number, which is the total price the market puts on the whole company.")
    with st.expander("Trading styles explained (intraday, swing, positional, long-term, F&O)"):
        for nm_, secs in styles.GUIDE.items():
            st.markdown(f"### {nm_}")
            for head_, items_ in secs:
                st.markdown(f"**{head_}**")
                for it_ in items_:
                    st.markdown(f"- {it_}")
    st.markdown("**Limits:** no tool can predict the market, and none is 99% accurate. Yahoo Finance data can be delayed or wrong. Bank debt ratios look high by nature. In India, giving paid buy or sell advice to others needs SEBI registration. Personal use is fine. Paper trade before using real money.")

footer()
maybe_refresh()
