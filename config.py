# config.py — NSE India Terminal
# All free data sources, zero cost

# ── Telegram (same bot as WH Alpha) ─────────────────────────
import os
TELEGRAM_TOKEN   = os.environ.get("TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")

# ── Alert threshold ──────────────────────────────────────────
MIN_CONVICTION = 2  # 1=all, 2=medium+, 3=high only

# ── Nifty 50 stocks ──────────────────────────────────────────
NIFTY50 = {
    "RELIANCE": "Reliance Industries",
    "TCS": "Tata Consultancy Services",
    "HDFCBANK": "HDFC Bank",
    "BHARTIARTL": "Bharti Airtel",
    "ICICIBANK": "ICICI Bank",
    "INFOSYS": "Infosys",
    "SBIN": "State Bank of India",
    "HINDUNILVR": "Hindustan Unilever",
    "ITC": "ITC",
    "LT": "Larsen & Toubro",
    "KOTAKBANK": "Kotak Mahindra Bank",
    "AXISBANK": "Axis Bank",
    "BAJFINANCE": "Bajaj Finance",
    "ASIANPAINT": "Asian Paints",
    "MARUTI": "Maruti Suzuki",
    "TITAN": "Titan Company",
    "SUNPHARMA": "Sun Pharmaceutical",
    "ULTRACEMCO": "UltraTech Cement",
    "WIPRO": "Wipro",
    "ONGC": "Oil & Natural Gas Corp",
    "NTPC": "NTPC",
    "POWERGRID": "Power Grid Corp",
    "M&M": "Mahindra & Mahindra",
    "TATAMOTORS": "Tata Motors",
    "HCLTECH": "HCL Technologies",
    "BAJAJFINSV": "Bajaj Finserv",
    "JSWSTEEL": "JSW Steel",
    "TATASTEEL": "Tata Steel",
    "TECHM": "Tech Mahindra",
    "ADANIPORTS": "Adani Ports",
    "COALINDIA": "Coal India",
    "DRREDDY": "Dr Reddy's Laboratories",
    "CIPLA": "Cipla",
    "EICHERMOT": "Eicher Motors",
    "INDUSINDBK": "IndusInd Bank",
    "GRASIM": "Grasim Industries",
    "HEROMOTOCO": "Hero MotoCorp",
    "DIVISLAB": "Divi's Laboratories",
    "BPCL": "Bharat Petroleum",
    "TATACONSUM": "Tata Consumer Products",
    "APOLLOHOSP": "Apollo Hospitals",
    "BAJAJ-AUTO": "Bajaj Auto",
    "BRITANNIA": "Britannia Industries",
    "NESTLEIND": "Nestle India",
    "ADANIENT": "Adani Enterprises",
    "HINDALCO": "Hindalco Industries",
    "SBILIFE": "SBI Life Insurance",
    "HDFCLIFE": "HDFC Life Insurance",
    "SHRIRAMFIN": "Shriram Finance",
    "TRENT": "Trent",
}

# ── Key mid/small caps & SSF stocks ─────────────────────────
MIDCAP_WATCHLIST = {
    "IRCTC": "Indian Railway Catering",
    "HAL": "Hindustan Aeronautics",
    "BEL": "Bharat Electronics",
    "IRFC": "Indian Railway Finance",
    "RECLTD": "REC Limited",
    "PFC": "Power Finance Corp",
    "NHPC": "NHPC",
    "SJVN": "SJVN",
    "ZOMATO": "Zomato",
    "PAYTM": "Paytm",
    "NYKAA": "FSN E-Commerce (Nykaa)",
    "DELHIVERY": "Delhivery",
    "POLICYBZR": "PB Fintech (PolicyBazaar)",
    "VEDL": "Vedanta",
    "MOTHERSON": "Samvardhana Motherson",
    "DIXON": "Dixon Technologies",
    "TATAPOWER": "Tata Power",
    "TORNTPHARM": "Torrent Pharmaceuticals",
    "BANDHANBNK": "Bandhan Bank",
    "FEDERALBNK": "Federal Bank",
    "IDFCFIRSTB": "IDFC First Bank",
    "PNB": "Punjab National Bank",
    "CANBK": "Canara Bank",
    "BANKBARODA": "Bank of Baroda",
    "SAIL": "Steel Authority of India",
    "NMDC": "NMDC",
    "GMRINFRA": "GMR Airports",
    "PIIND": "PI Industries",
    "ASTRAL": "Astral",
    "ABCAPITAL": "Aditya Birla Capital",
}

# ── All tracked stocks combined ──────────────────────────────
ALL_STOCKS = {**NIFTY50, **MIDCAP_WATCHLIST}

# ── Sector keywords ──────────────────────────────────────────
SECTORS = {
    "banking": "SECTOR:BANKING",
    "bank": "SECTOR:BANKING",
    "nbfc": "SECTOR:BANKING",
    "it sector": "SECTOR:IT",
    "software": "SECTOR:IT",
    "infosys": "INFOSYS",
    "pharma": "SECTOR:PHARMA",
    "pharmaceutical": "SECTOR:PHARMA",
    "defence": "SECTOR:DEFENCE",
    "defense": "SECTOR:DEFENCE",
    "psu": "SECTOR:PSU",
    "auto": "SECTOR:AUTO",
    "automobile": "SECTOR:AUTO",
    "fmcg": "SECTOR:FMCG",
    "real estate": "SECTOR:REALTY",
    "realty": "SECTOR:REALTY",
    "metal": "SECTOR:METALS",
    "steel": "SECTOR:METALS",
    "energy": "SECTOR:ENERGY",
    "oil": "SECTOR:ENERGY",
    "telecom": "SECTOR:TELECOM",
    "infrastructure": "SECTOR:INFRA",
    "infra": "SECTOR:INFRA",
    "power": "SECTOR:POWER",
    "insurance": "SECTOR:INSURANCE",
    "cement": "SECTOR:CEMENT",
    "chemical": "SECTOR:CHEMICALS",
    "ipo": "SECTOR:IPO",
}

# ── Bullish keywords ─────────────────────────────────────────
BULLISH_WORDS = [
    "rate cut", "rate reduction", "stimulus", "boost", "support",
    "contract", "order win", "order book", "highest ever", "record profit",
    "profit up", "revenue up", "earnings beat", "strong results",
    "buy rating", "target raised", "upgrade", "outperform",
    "fii buying", "fii inflow", "dii buying", "bulk deal buy",
    "promoter buying", "buyback", "dividend", "bonus",
    "approved", "clearance", "launch", "expansion", "capex",
    "infrastructure push", "plI scheme", "production linked",
    "merger", "acquisition", "deal signed", "mou signed",
    "52-week high", "breakout", "cup and handle",
    "gst collection", "iip data", "gdp growth",
]

# ── Bearish keywords ─────────────────────────────────────────
BEARISH_WORDS = [
    "rate hike", "repo rate hike", "inflation surge", "cpi high",
    "earnings miss", "profit down", "revenue miss", "loss",
    "sebi notice", "sebi ban", "regulatory action", "fraud",
    "fii selling", "fii outflow", "dii selling", "bulk deal sell",
    "promoter selling", "pledge shares", "debt concern",
    "downgrade", "target cut", "sell rating", "underperform",
    "f&o ban", "circuit breaker", "halt", "suspended",
    "52-week low", "breakdown", "support broken",
    "recession", "slowdown", "gdp miss",
    "rupee fall", "dollar surge", "current account deficit",
]

# ── High conviction trigger phrases ──────────────────────────
HIGH_CONVICTION_PHRASES = [
    "rbi policy", "repo rate", "rbi governor",
    "union budget", "finance minister", "nirmala sitharaman",
    "fii bought", "fii sold", "bulk deal",
    "sebi order", "sebi notice",
    "promoter bought", "promoter sold",
    "quarterly results", "q1 results", "q2 results", "q3 results", "q4 results",
    "earnings", "net profit", "revenue",
    "52-week high", "52-week low",
    "circuit", "upper circuit", "lower circuit",
    "order win", "contract win", "deal signed",
    "modi", "government scheme", "pli scheme",
    "gsec yield", "bond yield", "10-year yield",
    "inflation", "cpi", "wpi",
]

# ── Free RSS/data sources ────────────────────────────────────
RSS_SOURCES = [
    {
        "name": "Economic Times Markets",
        "url": "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms",
        "type": "MARKET_NEWS",
        "conviction": 2,
    },
    {
        "name": "Economic Times Stocks",
        "url": "https://economictimes.indiatimes.com/markets/stocks/rssfeeds/2146842.cms",
        "type": "STOCK_NEWS",
        "conviction": 2,
    },
    {
        "name": "Moneycontrol News",
        "url": "https://www.moneycontrol.com/rss/MCtopnews.xml",
        "type": "MARKET_NEWS",
        "conviction": 2,
    },
    {
        "name": "Business Standard Markets",
        "url": "https://www.business-standard.com/rss/markets-106.rss",
        "type": "MARKET_NEWS",
        "conviction": 2,
    },
    {
        "name": "Google News: NSE India",
        "url": "https://news.google.com/rss/search?q=NSE+India+stocks+Nifty&hl=en-IN&gl=IN&ceid=IN:en",
        "type": "MARKET_NEWS",
        "conviction": 2,
    },
    {
        "name": "Google News: RBI Policy",
        "url": "https://news.google.com/rss/search?q=RBI+repo+rate+India+2026&hl=en-IN&gl=IN&ceid=IN:en",
        "type": "MACRO",
        "conviction": 3,
    },
    {
        "name": "Google News: SEBI",
        "url": "https://news.google.com/rss/search?q=SEBI+order+notice+India+2026&hl=en-IN&gl=IN&ceid=IN:en",
        "type": "SEBI",
        "conviction": 3,
    },
    {
        "name": "Google News: FII DII",
        "url": "https://news.google.com/rss/search?q=FII+DII+buying+selling+India+NSE+2026&hl=en-IN&gl=IN&ceid=IN:en",
        "type": "FII_DII",
        "conviction": 3,
    },
    {
        "name": "Google News: India Budget Modi",
        "url": "https://news.google.com/rss/search?q=Modi+India+budget+scheme+infrastructure+2026&hl=en-IN&gl=IN&ceid=IN:en",
        "type": "GOVT_POLICY",
        "conviction": 3,
    },
    {
        "name": "Google News: India Earnings",
        "url": "https://news.google.com/rss/search?q=India+quarterly+results+earnings+profit+2026&hl=en-IN&gl=IN&ceid=IN:en",
        "type": "EARNINGS",
        "conviction": 3,
    },
    {
        "name": "Google News: Bulk Block Deals",
        "url": "https://news.google.com/rss/search?q=bulk+deal+block+deal+NSE+BSE+2026&hl=en-IN&gl=IN&ceid=IN:en",
        "type": "BULK_DEAL",
        "conviction": 3,
    },
    {
        "name": "Google News: India Inflation",
        "url": "https://news.google.com/rss/search?q=India+CPI+inflation+WPI+2026&hl=en-IN&gl=IN&ceid=IN:en",
        "type": "MACRO",
        "conviction": 3,
    },
    {
        "name": "Google News: India Bond Yield",
        "url": "https://news.google.com/rss/search?q=India+10+year+bond+yield+gsec+2026&hl=en-IN&gl=IN&ceid=IN:en",
        "type": "BONDS",
        "conviction": 2,
    },
]
