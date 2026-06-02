# scanner.py — NSE India data scanner
import requests
import feedparser
from datetime import datetime, timezone, timedelta
from analyzer import analyze_entry
from config import RSS_SOURCES, ALL_STOCKS

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; NSETracker/1.0)"}

def is_recent(parsed_time, hours=24):
    if not parsed_time: return True
    try:
        dt = datetime(*parsed_time[:6], tzinfo=timezone.utc)
        return dt > datetime.now(timezone.utc) - timedelta(hours=hours)
    except: return True

# ── RSS Scanner ──────────────────────────────────────────────
def scan_rss():
    signals = []
    for src in RSS_SOURCES:
        try:
            print(f"  [RSS] {src['name']}")
            feed = feedparser.parse(src["url"])
            for entry in feed.entries[:15]:
                if not is_recent(getattr(entry, "published_parsed", None)): continue
                sig = analyze_entry(
                    title=getattr(entry, "title", ""),
                    summary=getattr(entry, "summary", ""),
                    source_type=src["type"],
                    base_conviction=src["conviction"],
                    url=getattr(entry, "link", ""),
                    published=getattr(entry, "published", ""),
                )
                if sig: signals.append(sig)
        except Exception as e:
            print(f"  [RSS] Error {src['name']}: {e}")
    return signals

# ── NSE FII/DII Data (published daily by NSE, free) ──────────
def scan_fii_dii():
    signals = []
    try:
        print("  [FII/DII] Fetching NSE data...")
        # NSE publishes FII/DII activity daily
        url = "https://www.nseindia.com/api/fiidiiTradeReact"
        resp = requests.get(url, headers={
            **HEADERS,
            "Referer": "https://www.nseindia.com",
            "Accept": "application/json",
        }, timeout=10)

        if resp.status_code == 200:
            data = resp.json()
            for item in (data if isinstance(data, list) else []):
                fii_net = float(str(item.get("fiiNet", "0")).replace(",", "") or 0)
                dii_net = float(str(item.get("diiNet", "0")).replace(",", "") or 0)
                date    = item.get("date", "")

                if abs(fii_net) > 1000:  # Only flag if > ₹1000 crore
                    sentiment = "bullish" if fii_net > 0 else "bearish"
                    conviction = 3 if abs(fii_net) > 3000 else 2
                    signals.append({
                        "type":             "FII_DII",
                        "symbol":           "NIFTY",
                        "company":          "Nifty 50 / Broader Market",
                        "all_symbols":      ["NIFTY"],
                        "title":            f"FII {'bought' if fii_net > 0 else 'sold'} ₹{abs(fii_net):,.0f} Cr | DII {'bought' if dii_net > 0 else 'sold'} ₹{abs(dii_net):,.0f} Cr",
                        "summary":          f"Net FII: ₹{fii_net:+,.0f} Cr | Net DII: ₹{dii_net:+,.0f} Cr",
                        "sentiment":        sentiment,
                        "conviction":       conviction,
                        "conviction_label": "HIGH" if conviction == 3 else "MEDIUM",
                        "conv_bar":         "█" * conviction + "░" * (3 - conviction),
                        "patterns":         [],
                        "amount":           f"₹{abs(fii_net):,.0f} Cr",
                        "source":           "NSE FII/DII",
                        "emoji":            "💰",
                        "url":              "https://www.nseindia.com/market-data/fii-dii-trading-activity",
                        "published":        date,
                        "market":           "NSE/BSE",
                    })
    except Exception as e:
        print(f"  [FII/DII] Error: {e}")
    return signals

# ── NSE F&O Ban List ─────────────────────────────────────────
def scan_fno_ban():
    signals = []
    try:
        print("  [F&O Ban] Checking NSE ban list...")
        url = "https://www.nseindia.com/api/fo-banlist"
        resp = requests.get(url, headers={
            **HEADERS,
            "Referer": "https://www.nseindia.com",
        }, timeout=10)

        if resp.status_code == 200:
            data = resp.json()
            banned = data.get("data", [])
            if banned:
                symbols = [b.get("symbol", "") for b in banned if b.get("symbol")]
                known = [s for s in symbols if s in ALL_STOCKS]
                if known:
                    signals.append({
                        "type":             "FNO",
                        "symbol":           known[0],
                        "company":          ALL_STOCKS.get(known[0], known[0]),
                        "all_symbols":      known,
                        "title":            f"F&O Ban Period: {', '.join(known[:5])}{'...' if len(known) > 5 else ''}",
                        "summary":          "These stocks are in F&O ban — no new positions allowed",
                        "sentiment":        "neutral",
                        "conviction":       2,
                        "conviction_label": "MEDIUM",
                        "conv_bar":         "██░",
                        "patterns":         ["F&O Ban Active"],
                        "amount":           None,
                        "source":           "NSE F&O",
                        "emoji":            "🎯",
                        "url":              "https://www.nseindia.com/market-data/fo-ban",
                        "published":        datetime.now().strftime("%Y-%m-%d"),
                        "market":           "NSE",
                    })
    except Exception as e:
        print(f"  [F&O] Error: {e}")
    return signals

# ── Macro: India 10yr Bond Yield (via investing.com RSS) ─────
def scan_bonds():
    signals = []
    try:
        print("  [Bonds] Checking India G-Sec yield...")
        url = "https://news.google.com/rss/search?q=India+10+year+bond+yield+gsec+RBI+2026&hl=en-IN&gl=IN&ceid=IN:en"
        feed = feedparser.parse(url)
        for entry in feed.entries[:5]:
            if not is_recent(getattr(entry, "published_parsed", None), hours=12): continue
            title = getattr(entry, "title", "")
            if any(w in title.lower() for w in ["yield", "bond", "gsec", "g-sec"]):
                sig = analyze_entry(
                    title=title,
                    summary=getattr(entry, "summary", ""),
                    source_type="BONDS",
                    base_conviction=2,
                    url=getattr(entry, "link", ""),
                    published=getattr(entry, "published", ""),
                )
                if sig: signals.append(sig)
    except Exception as e:
        print(f"  [Bonds] Error: {e}")
    return signals

# ── Master scan ──────────────────────────────────────────────
def run_all_scans():
    print("\n[NSE Scanner] Starting...")
    all_signals = []

    all_signals.extend(scan_rss())
    all_signals.extend(scan_fii_dii())
    all_signals.extend(scan_fno_ban())
    all_signals.extend(scan_bonds())

    # Sort by conviction
    all_signals.sort(key=lambda s: s["conviction"], reverse=True)
    print(f"[NSE Scanner] Total: {len(all_signals)} signals")
    return all_signals
