"""Edit these lists to track your own stocks. Symbols are Yahoo Finance symbols.
NSE stocks end in .NS, BSE stocks in .BO, Hong Kong in .HK, Shanghai in .SS, Shenzhen in .SZ."""

WATCHLISTS = {
    "India": {
        "Nifty 50 (index)": "^NSEI",
        "Sensex (index)": "^BSESN",
        "Reliance Industries": "RELIANCE.NS",
        "TCS": "TCS.NS",
        "HDFC Bank": "HDFCBANK.NS",
        "Infosys": "INFY.NS",
        "ICICI Bank": "ICICIBANK.NS",
        "State Bank of India": "SBIN.NS",
        "ITC": "ITC.NS",
        "Larsen & Toubro": "LT.NS",
        "Bharti Airtel": "BHARTIARTL.NS",
        "Hindustan Unilever": "HINDUNILVR.NS",
    },
    "US": {
        "S&P 500 (index)": "^GSPC",
        "Nasdaq Composite (index)": "^IXIC",
        "Apple": "AAPL",
        "Microsoft": "MSFT",
        "NVIDIA": "NVDA",
        "Alphabet (Google)": "GOOGL",
        "Amazon": "AMZN",
        "Meta": "META",
        "Tesla": "TSLA",
        "JPMorgan Chase": "JPM",
    },
    "China / Hong Kong": {
        "Hang Seng (index)": "^HSI",
        "Shanghai Composite (index)": "000001.SS",
        "Tencent": "0700.HK",
        "Alibaba": "9988.HK",
        "Meituan": "3690.HK",
        "BYD": "1211.HK",
        "Kweichow Moutai": "600519.SS",
    },
}
