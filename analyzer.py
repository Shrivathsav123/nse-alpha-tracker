# analyzer.py — NSE signal analyzer
import re
from config import (ALL_STOCKS, SECTORS, BULLISH_WORDS,
                    BEARISH_WORDS, HIGH_CONVICTION_PHRASES)

TYPE_CONFIG = {
    "MARKET_NEWS":  {"label": "MARKET",     "emoji": "📈"},
    "STOCK_NEWS":   {"label": "STOCK",      "emoji": "🔔"},
    "MACRO":        {"label": "MACRO",      "emoji": "🏦"},
    "SEBI":         {"label": "SEBI",       "emoji": "⚖️"},
    "FII_DII":      {"label": "FII/DII",    "emoji": "💰"},
    "GOVT_POLICY":  {"label": "GOVT",       "emoji": "🇮🇳"},
    "EARNINGS":     {"label": "EARNINGS",   "emoji": "📊"},
    "BULK_DEAL":    {"label": "BULK DEAL",  "emoji": "🐋"},
    "BONDS":        {"label": "BONDS",      "emoji": "📉"},
    "TECHNICAL":    {"label": "TECHNICAL",  "emoji": "📐"},
    "FNO":          {"label": "F&O",        "emoji": "🎯"},
}

def normalize(text):
    return (text or "").lower().strip()

def find_stocks(text):
    text_lower = normalize(text)
    found = {}
    for symbol, name in ALL_STOCKS.items():
        if symbol.lower() in text_lower or name.lower() in text_lower:
            found[symbol] = name
    for keyword, sector in SECTORS.items():
        if keyword in text_lower and sector not in found:
            found[sector] = keyword
    return found

def score_sentiment(text):
    t = normalize(text)
    bull = sum(1 for w in BULLISH_WORDS if w in t)
    bear = sum(1 for w in BEARISH_WORDS if w in t)
    if bull > bear: return "bullish", bull
    if bear > bull: return "bearish", bear
    return "neutral", 0

def score_conviction(text, source_type, base):
    t = normalize(text)
    score = base
    for phrase in HIGH_CONVICTION_PHRASES:
        if phrase in t:
            score = min(score + 1, 3)
            break
    if re.search(r'₹[\d,]+\s*(?:crore|lakh|billion)|[\d,]+\s*crore', t):
        score = min(score + 1, 3)
    if source_type in ("SEBI", "EARNINGS", "BULK_DEAL", "GOVT_POLICY"):
        score = min(score + 1, 3)
    return score

def detect_technical_pattern(text):
    t = normalize(text)
    patterns = []
    if "cup and handle" in t: patterns.append("Cup & Handle")
    if "breakout" in t: patterns.append("Breakout")
    if "breakdown" in t: patterns.append("Breakdown")
    if "support" in t: patterns.append("Support Level")
    if "resistance" in t: patterns.append("Resistance Level")
    if "52-week high" in t or "52 week high" in t: patterns.append("52-Week High")
    if "52-week low" in t or "52 week low" in t: patterns.append("52-Week Low")
    if "upper circuit" in t: patterns.append("Upper Circuit 🔥")
    if "lower circuit" in t: patterns.append("Lower Circuit ⚠️")
    if "rsi" in t: patterns.append("RSI Signal")
    if "golden cross" in t: patterns.append("Golden Cross")
    if "death cross" in t: patterns.append("Death Cross")
    return patterns

def detect_amount(text):
    patterns = [
        r'₹[\d,]+\s*(?:trillion|billion|crore|lakh)',
        r'[\d,]+\s*crore',
        r'[\d,.]+\s*billion',
        r'rs\.?\s*[\d,]+\s*crore',
    ]
    for p in patterns:
        m = re.search(p, text, re.IGNORECASE)
        if m: return m.group(0).strip()
    return None

def analyze_entry(title, summary, source_type, base_conviction, url="", published=""):
    full = f"{title} {summary or ''}"
    stocks = find_stocks(full)
    if not stocks: return None

    sentiment, _ = score_sentiment(full)
    conviction = score_conviction(full, source_type, base_conviction)
    patterns = detect_technical_pattern(full)
    amount = detect_amount(full)

    company_stocks = {k: v for k, v in stocks.items() if not k.startswith("SECTOR:")}
    sector_stocks  = {k: v for k, v in stocks.items() if k.startswith("SECTOR:")}

    if company_stocks:
        primary = list(company_stocks.keys())[0]
        name    = list(company_stocks.values())[0]
    else:
        primary = list(sector_stocks.keys())[0]
        name    = list(sector_stocks.values())[0].title()

    all_syms = [k for k in stocks if not k.startswith("SECTOR:") and not k.startswith("PRIV:")]
    cfg = TYPE_CONFIG.get(source_type, {"label": source_type, "emoji": "📰"})

    return {
        "type":             source_type,
        "symbol":           primary,
        "company":          name,
        "all_symbols":      all_syms,
        "title":            title.strip()[:180],
        "summary":          (summary or "")[:300],
        "sentiment":        sentiment,
        "conviction":       conviction,
        "conviction_label": ["", "LOW", "MEDIUM", "HIGH"][conviction],
        "conv_bar":         "█" * conviction + "░" * (3 - conviction),
        "patterns":         patterns,
        "amount":           amount,
        "source":           cfg["label"],
        "emoji":            cfg["emoji"],
        "url":              url,
        "published":        published,
        "market":           "NSE/BSE",
    }
