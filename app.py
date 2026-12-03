# Market Signals: single-file build.
# The helper code (scoring, trading styles, signals, data, backtest, watchlists) is packed inside this file,
# so updating the website only needs this one file. It is generated, so ask Claude for changes instead of editing the packed block.
import base64 as _b64, sys as _sys, types as _types, zlib as _zlib

_PACKED = {
    "watchlists": (
        "eNptU11v2jAUfedXXOWh6iTEwqZ2ZdIekvARjyQgHNjowyQDhlgEm8VmlE7977NNO3BUR4nle07ux7m+nuf1VkyBKqikUDKpJCgB"
        "qiLLLZzEoQJx5CCVWG5lC/BptxClBFJRmJNCCOgzTviSgjwjrUaGe690oHwFjEMrw00IL2ZjCkdNiAXfwNB8jCUeNgEXhG8KwqwB"
        "Y2Og/Fm/Z8Njy/O8RuNHkEdxgnCO4Rv8bYBeHuIrRryvr0drythaneDOh1vGV/Tpg0a9Xzo75DUvJEy5pE8ORWeKs2vOhJbM1qiD"
        "HKSqGJWGOOklKMiini7vmp1H2KB6qwFxtx9BSPjWwOYQBtmwxkF8LeTJukdZf15HI/38d2FP7/jAiihqWSDW8CaMh0OU1f3lkXWU"
        "RzUgIZXUot9ALg6LShhSktc4YUEqxSBglaKlYYRxMMmRfpN64czqRjhMOSvpH1pZBVDWnWYomU0u9Jfz5k2x20p8M9aNdDs5wOPo"
        "OkpG5Ir8hkjs9kIyrcA1Gf1EDjnY70tqkCAYJ9dAypaVkGKtDJjifu6EmKEuCgySzbqB46/cF2RBFdwOhNiU1EYdjEYDx3mwI8+C"
        "27Dpo3PFUqpsk9Je7vjNqSwtkOPEAb6PU1FttKRRQaStRFtqKkaFnk34eJkzV9RYzxro+79xlIqxOx9vE/murr5ZbT2pbs56VrgV"
        "0P/i+3qwXaXYgixsTZ3Ow0MNTSlTB2Il+nzfqf8bzrsGaX9qt2vI8EjZshBHSMVBEWZY975/1+5cctOqvDT+AfqqOA4="
    ),
    "signals": (
        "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"
        "MKXCsRP1MpPJ5k/l0+DZ42Zs7MK2ydjVO4dq+3lCWzH2nLz1eTrPr2O+1QdKtpyi2I6bA/Lg6XRAyxpP7Z56NadTKs2LTSvVSGo6"
        "fpFJqa6M0cjO71GzVEYnFG6GZWG02WCwUMiHaG8SJSHlkE5TUaypsCJWbBBWLSfsUJjOYVlzmuaKGnaLvh8cXCkxPjxWZ549YQ33"
        "GofrLOHeVPZIMeEad1a+k4W3xq7cGN/s3s9wxd5vcPOdH+Bs69e39NH97rJCQiRSdxdixbXyrocHlEtmEsaFSi0SJfluPamRB7jV"
        "hQYjUg8FdwXvrH4hvLm77ZBiJjUpGoIJfxe3QQya31TalaDz+1iz9x5LAHWoMzAa2vsMQaXc4vAPiMDZ/pD4FCbrDEyyhs9Frtab"
        "Xzhit5xWaCieNtljiy41mHAyUL65+wojE7Pb1nIDb9UZCQavPCbXOya3Ooa/tLBgLTZE1FHd0sa7tLCtmG2dZ8vFAYxWTR1ySQ06"
        "8hRn6fOLqkIc1B3VLEAReXnuTOjWeZnMvIrs49H/ALekDeE="
    ),
    "styles": (
        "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"
    ),
    "backtest": (
        "eNqFVdtu4zYQffdXDAS0kLKOIqfYPgTrfeglj/uSoIvCMAxaGlnEUqRCUpsYQf69h6R8S7uoESDi8Mz9zDDLsgfZD4ppK+pvnp0n"
        "05LvmDzXnZa1UORqY7mk+1E3omfthXIkdEOanx110nlj9yQskzaexHchldgqnrXW9NRaZnJmtDW7OT7IaLV/Z38Q1lMtNG2D1Hlu"
        "qDMaH2pfZlk2Q3wGCD32A/w40sNBNCAMCPA3NMmfkzsd4psAomk2UjdwgyARwNHpJia1cWwlu9ls1nBLm569lbXLbXE3I/wsLcmW"
        "jTWDFnkRRbIlxRoI+kS/VAkWoexHq+kL4o4yfoJuvqAPZIuyRuTWNJOJPQvrcDvZuaHbj7fxoha74JGfSqlMvbperOnqKhi5SToF"
        "XdMiRHCO+EwVsXJM14uyimaaJrhGADcBCN+9eMmjblH2Uk9RuE7YgWOCPQtIAbel84iSrlDi0j1ZnyO0Ing83By9VZOzKe/X7NGA"
        "F4fjT9kdWQO+5Pl5rCEEGF9U1Rxfc8r+Rlqgw7+0YiVOwGOVwy/7ik56Cl0500DS54YfYnbH25TsnG6Lt6nXdtSbA+PzwOE5bcf9"
        "Rvjlr7DBL9JvtqzM8/IjjrVxOA5uuagmZoCWv417eu5Yp/Ggz8vJAFjOSqUr6akVCnSMts7MlvRoRcMYHzEMAIaBaATY3Xq28ZSI"
        "HPkf2xWdLH9A4PyS5zGhYuqzD9O1nIa4lajd5rtQMuL55UTrBJQucviM2EKi3X8JNfKf1hqbZ18w5azNuOuOw+/NaX3kmjHAt1X1"
        "gTxylHoXMnNhrTTCi6LMjoF5tGQwYRZQ5NU6iltjCeM7lfUUByIEKaXT4Kor7i4oEU0FK0cpq5RREEMe15U79ei/1Rc/UF9M6p/O"
        "Gvh/ASCtMrYW5AuXKeeU7NCUD6ltOM8p9mGZ+hO/59T4/cDLVhnhi8OYQTGUe5X9rozjbF0Otd/UndA7zgs0ViksqSrBO1ZhCYQg"
        "XCdbny/eIxx6E0zmEXoVHVxHvbKRbQuLYuvO7QJzGANsCkxaVRWryJm71LhtF5YJ+wthJ1Q7rbpthxWDZZfyMc+hEq9vx55rPC0Y"
        "HRVav8qzr53BmzSgTKbJglzWnAdmFhjvPLsPPI7Wj5egUDin+weuDXp2AQiHOSUb61P/gvPnzoSxDT2Z/D+E+vBuH7TDZ7QaRv5n"
        "vE0qhIR81pcs6JHR8Q1J1tLuc2pdXCDBrv5S91CUVZ4KgYiKNez1EeXDg5qY8wdm6N4Ckwd4UT5Oz80o/f494vWUxl16jFIupwcJ"
        "q/IsqQmEzE6It+JyzydPgKYPGIjBQRD/v9vVPm45XErt88i1Az0mmoUXpSjd2OehcZmXPWMxbXphv7GHXpyBS8X0XGGT/wM+VZ3n"
    ),
    "data": (
        "eNrVGO2O27jx/z4FQbRdqXV0dtotDot6gWRv2w2S2wTx3hWt4Ri0RNk8S6RKUnYcY//0XfoQ/dtH6ZN0hqRkKfYmuTvcjxrJihwO"
        "h/PF+SCl9FlREMntVuk1YWnKjSGF2HBDVlxzEv2NrZQifxaSyZSTjWBkl/tJnFBKz0RZKW2JrMtqR5ghsmpAFZMZAOBflTWwZi9C"
        "d/nZ2VnGc5Jzm67mK2Gs0rvIinTN9YBUXAuVjenFjsaXZwR+WU7GsCu5dxgBMU6ajWGD/wwIq62as+yH2tjxva557GiIHMkIQ+6U"
        "5ERpmCW8rOzOH4E/zYTh5HtW1PxGa6WjnN4pUmkBbGfMMpLDtvO9P/7hPCHXK56uiV1xYnblQhUkQgz+npVVwcnbm1cvnt1d3yR3"
        "Ezzv2bM3r0BzHW4SITP+PrEfkC2prGPtwE6DALJ3cOeFSlkhPvAIsT21VBUGsKap4zAlQpIpfV1xSQeE3orlCr+v1BY/14UyHAff"
        "q6IuOZ0hL24LHJIiTJqZo6q5rTWCp0h/lmRaVZJFpl4YbsfTQGkW94wpZK4aA3lRwFeuVQk+sXNKTIhzrHMDXHsol1mlhLRE5ZZL"
        "wqTZcm3IH4YjkmtVkrRQdUYM1xsAD4hRJGfguguGulfgs8uV5doTR8fEQ+0ph3ErqKE5iquZXPLoaXxQuNUdZ3BWAmGAkE1w0F/J"
        "/SJ4Oim4jHASkyty0SfQUWOPBH+f8sqSG/cRSvZ3VcwYB1A1yrF/ODviLheOr5wZO+9RRvHWoCTtvSCiJdNrbq9ZhTb3k3kKs3hA"
        "ImpWTHPzurbGgiRCLhHJAz1CLnK7u9+qv3K+bhxpx5mGSwuTI5TgYw6jgHE860t2pGH8bUCUXEyB5dnRGuh5070dTuE4iYQRErlO"
        "ebQZkLxQzMZ+tUqEgVgTbeL4+LCg1ul6hqfiLsDrYX3aNj37PI7aogTrw5H9mMdZVgjJTRv1ClEKO/46sNxTlLC8NCcjoORbg7Fl"
        "OvsMP4GNgOf9KkzQY4RFb3HnTC8dJx3DWWEhmo1hOVlyG1E3pzGeGzWwVEm4u9ZD9w9xD/OsY00H6qsUuElYBdEqi9xqfFpxaa01"
        "l+lu7mNtP8igPB6Q1EBKR22YtQkQNlthV1FEIRSjfybPX9PYserkjui7u8nNC1x593xyM7mj8ZHm6H//+W96giZNbl/SQGo8BgK3"
        "kxf0ePfty1/R0xxNPEeTv9P4xKn/+RftaoMCFa+NBahihdd5DvY7CrgvXN6oDc8wQv5QZ0vu0pSCEIqx08cBF0IxqjsfYCGJ9WLo"
        "L6vTFgX4hfoiusNQQi6G8c/QtANj2lNySV7in+gWIj2ZcLmMf5INhvgbBaTrFdQxJJqsgOaKCYKpTRm4OXHfUO/+MnlzjRu+mwD2"
        "b96AVChWP1VazTK2O7LevQIoJEhchpiM6rx4UgpZWw4mg9QYoRLAnAWz3FhIjcbAbXdyATQYF6Jmihk6i78gK7oKy35cUdFRBiIA"
        "n5B7WQEVWUm/uJh6hOJFn+Lox5A8qs+oVKTRoq/Qoo4CSgAueFDCwDkOcNOUaissWTvbcw6a+kWqs7aO+lwFBWzMTV0C+7vI8TUg"
        "qL6DY3zDTarFgneN3zhJcIKEvKmhes9rmboMgDKGIr91A0cbAzp+H2eqrXMQ60ebIqgSp81JTknTJ6NZIpUuvZo8lmlwph3MLhbe"
        "eCDlM9aCQ7zCjITaaRme4uzEzj8dNqo255tQH88SARabDoO4leabFscf4xGA6RiVgbWeh8eEF6ACX3mtBCRwBf+hHuue4UqmWVKy"
        "91EcDw5wrJMALGQfHCQ5HOmIb8BbOzSbuj0BV4HtyFUDw0hhPF/DZOg2s82y3ezV1e63TBTR02GclJzJE5QQvU9so4EWsvOVowv4"
        "+LkiQ1d44QKO3RZ/IoU6LDhCukJGnIK+8np+QkZuZckqWFEfg7XEDcA0QAoorv2yN5NCh4kcsWbxgAhswfgKxg33F97JMBAd6h43"
        "bQqPiC6VyqjrhYDRq3EjB10wjFg53Z9/V50fr59/o7by/IHs2cJEsBST35LRcHiZPM0ffu1bHA1ZGDONu7Uog1B1iM3QDrb3DAmA"
        "KtBhQd/D0eGyfcSp5DXckQKTC/owUHe0MNN/4gTk9lGSrfBoi6sj2cMx+5bFroz7c+wFuD4/2n8OLQDAH4AtJj/F26MC5vRbKFm8"
        "+sAjGdmjV3RPd10cyWqNMdB14iEOPkK7lRR9CDhNvu7I2sDRAk8DvGXmRCtB79S2DcASmh7HAaoDelk3htCTnDzu5E7Q18mNXX66"
        "G4XXaimyDCr0w06oHZxeuu6FGezQGun4C9wrD9HAt9wa8+AeQkBQ/xDVH858OnyCgZ5hebmE6PE7qP8GZLsS6Qp3QbezCeLA/isy"
        "Si6CNB0k18e3SChyg4RixKSbS/cUUgynlygsXAN0K5jgB2YKA/slgXBMXZd66cIzxX700kVpioEDx/CBWYq1HA9ziCGBjAfPqxRR"
        "4Wb3HYCCp4c1GAG67mCDkyJXyiBTysB448PqJQZJP51rBgkaIRp7bu+1MDWBv7kVboM5pE3EQ1shFL8PTWfkH1LmlVa5KLh/jPD2"
        "XfOdexkC6eXyjpXcN/hK23bCU6CFIzinNtB44jhVtWyGwrovNNvW7djyBRa8OMzrorgHPm/KqlA7zs1H18Qd+7w22OmaiS9tDu8Q"
        "4VHi5COEyx8T/xIBU/BIAf3y8s2NW1R6y3TmJ83STXV0eiY2IgOvfhs4X3CoS3D/iVeNE88Y7uXvXj1Xau2noF77LdNLIT1TyrLi"
        "Ld9wWfOjo/nC3qubf9RBe95xX8sDBJp173hO3c6Cr/McTtSG+gyFaXG/viTOoN3Geh37dx4MAGhh/0BUTSkUtY0XUHzgWCholKvp"
        "STPMkCKsBQdopgfTzHrla9XrXVKwVNF5vej3CG3B+panXNpDYRi2kaqAHICBwzf1ljTKIOj1JJJMbHgcngp9ZQ9bsZrPeMF2PGtr"
        "Wd9XoKLoqISL4RsM5ALGvx+6ycjP/gizh2nD6ewnvCy3UjaDn/O0DAXzvqHz0GoG7dq8MBONIREi9/azfQ3/krYGWples+KASH1M"
        "qizBeww3sKyget5G9sPYfoiPOxrXZPZaIh+kjwgcHgv+z5+3B6iis/8BNPSnuQ=="
    ),
    "trader": (
        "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"
    ),
}
for _name, _blob in _PACKED.items():
    _mod = _types.ModuleType(_name)
    _mod.__file__ = _name + ".py"
    exec(compile(_zlib.decompress(_b64.b64decode(_blob)).decode("utf-8"), _name + ".py", "exec"), _mod.__dict__)
    _sys.modules[_name] = _mod
del _name, _blob, _mod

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


def _ts(t):
    return t.strftime("%Y-%m-%d %H:%M:%S")


def _plain(v):
    """Plotly gets plain Python lists and ISO date strings, so newer pandas/plotly versions cannot mis-read dates."""
    if isinstance(v, (pd.Series, np.ndarray, pd.Index)):
        v = v.tolist()
    if isinstance(v, (list, tuple)):
        return [_ts(a) if isinstance(a, pd.Timestamp) else (None if isinstance(a, float) and np.isnan(a) else a) for a in v]
    return v


def trace(cls, **kw):
    return cls(**{k: (_plain(v) if k in ("x", "y", "open", "high", "low", "close", "marker_color") else v) for k, v in kw.items()})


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
        fig.add_trace(trace(go.Scatter, x=sess.index, y=sess["Close"], name="Price", line=dict(color=GREEN if up else RED, width=2.5)), row=1, col=1)
        fig.add_hline(y=ds["prev"], line_dash="dash", line_color="#94a3b8", annotation_text="Previous close", row=1, col=1)
        if vol_ok:
            fig.add_trace(trace(go.Bar, x=sess.index, y=sess["Volume"], name="Volume", marker_color="#94a3b8"), row=2, col=1)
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
    fig = go.Figure(trace(go.Candlestick, x=view.index, open=view["Open"], high=view["High"], low=view["Low"], close=view["Close"], name="Candles",
                                   increasing_line_color=GREEN, decreasing_line_color=RED, increasing_fillcolor=GREEN, decreasing_fillcolor=RED))
    for k, colr in zip(smas, ["#f08c00", "#8b2fe8"]):
        sm = df["Close"].rolling(k).mean().tail(n)
        fig.add_trace(trace(go.Scatter, x=sm.index, y=sm, name=f"{k}-candle avg", line=dict(color=colr, width=1.8)))
    fig.update_xaxes(rangeslider_visible=False, rangebreaks=[dict(bounds=["sat", "mon"])])
    fig.update_layout(template="plotly_white", height=430, margin=dict(l=0, r=0, t=10, b=0), hovermode="x unified", legend=dict(orientation="h", y=1.07),
                      paper_bgcolor="white", plot_bgcolor="white")
    st.plotly_chart(fig, config={"displayModeBar": False})


def candle_chart(r, view, mode):
    f = r["feat"].reindex(view.index)
    step = r["next_start"] - r["last_time"]
    vol_ok = "Volume" in view and view["Volume"].fillna(0).sum() > 0
    fig = make_subplots(rows=2 if vol_ok else 1, cols=1, shared_xaxes=True, vertical_spacing=0.03, row_heights=[0.78, 0.22] if vol_ok else [1])
    fig.add_trace(trace(go.Candlestick, x=view.index, open=view["Open"], high=view["High"], low=view["Low"], close=view["Close"], name="Candles",
                                 increasing_line_color=GREEN, decreasing_line_color=RED, increasing_fillcolor=GREEN, decreasing_fillcolor=RED), row=1, col=1)
    fig.add_trace(trace(go.Scatter, x=view.index, y=f["ema9"], name="9-candle avg", line=dict(color="#f08c00", width=1.5)), row=1, col=1)
    fig.add_trace(trace(go.Scatter, x=view.index, y=f["ema21"], name="21-candle avg", line=dict(color="#8b2fe8", width=1.5)), row=1, col=1)
    if r["ref_name"] == "VWAP":
        fig.add_trace(trace(go.Scatter, x=view.index, y=f["ref"], name="VWAP", line=dict(color=BLUE, width=1.8, dash="dot")), row=1, col=1)
    for typ, sym, colr in [("BUY", "triangle-up", GREEN), ("SELL", "triangle-down", RED)]:
        pts = [m for m in r["markers"] if m["type"] == typ and m["time"] in view.index]
        if pts:
            fig.add_trace(trace(go.Scatter, x=[m["time"] for m in pts], y=[m["price"] for m in pts], mode="markers", name=typ.capitalize() + " signal",
                                     marker=dict(symbol=sym, size=13, color=colr, line=dict(color="white", width=1))), row=1, col=1)
    p = r["plan"]
    if p:
        for lab, key, colr, dash in [("Entry", "entry", BLUE, "dot"), ("Stop", "stop", RED, "dash"), ("Target", "target", GREEN, "dash")]:
            fig.add_hline(y=p[key], line_color=colr, line_dash=dash, annotation_text=f"{lab} {p[key]:,.2f}", annotation_position="top left", row=1, col=1)
    dcol = {"Up": GREEN, "Down": RED}.get(r["direction"], "#94a3b8")
    fig.add_vrect(x0=_ts(r["next_start"]), x1=_ts(r["next_start"] + step), fillcolor=dcol, opacity=0.18, line_width=0,
                  annotation_text=f"Next: {r['direction']}", annotation_position="top left", row=1, col=1)
    if vol_ok:
        fig.add_trace(trace(go.Bar, x=view.index, y=view["Volume"], name="Volume", marker_color=np.where(view["Close"] >= view["Open"], GREEN, RED).tolist(), opacity=0.5), row=2, col=1)
    fig.update_xaxes(rangeslider_visible=False, range=[_ts(view.index[0] - step), _ts(r["next_start"] + step * 3)])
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
            fig.add_trace(trace(go.Candlestick, x=d.index, open=d["Open"], high=d["High"], low=d["Low"], close=d["Close"], name="Price",
                                         increasing_line_color=GREEN, decreasing_line_color=RED), row=1, col=1)
        else:
            fig.add_trace(trace(go.Scatter, x=ind.index, y=ind["close"], name="Price", line=dict(color=BLUE, width=2.5)), row=1, col=1)
        fig.add_trace(trace(go.Scatter, x=ind.index, y=ind["sma50"], name="50-day avg", line=dict(color="#f08c00", width=2)), row=1, col=1)
        fig.add_trace(trace(go.Scatter, x=ind.index, y=ind["sma200"], name="200-day avg", line=dict(color="#8b2fe8", width=2)), row=1, col=1)
        if vol_ok:
            fig.add_trace(trace(go.Bar, x=d.index, y=d["Volume"], name="Volume", marker_color="#94a3b8"), row=2, col=1)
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
            fig.add_trace(trace(go.Scatter, x=bt["equity"].index, y=bt["equity"]["Strategy"], name="Strategy", line=dict(color=GREEN, width=2.5)))
            fig.add_trace(trace(go.Scatter, x=bt["equity"].index, y=bt["equity"]["Buy & hold"], name="Buy & hold", line=dict(color="#8b2fe8", width=2)))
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
