# telegram_bot.py — NSE India alert formatter
import requests
import os
from config import MIN_CONVICTION

TELEGRAM_TOKEN   = os.environ.get("TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")

SENT_EMOJI   = {"bullish": "🟢", "bearish": "🔴", "neutral": "🟡"}
CONV_BAR     = {1: "░░░", 2: "▓▓░", 3: "▓▓▓"}

def send_message(text):
    if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
        print("[Telegram] Missing credentials"); return False
    try:
        resp = requests.post(
            f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage",
            json={"chat_id": TELEGRAM_CHAT_ID, "text": text,
                  "parse_mode": "HTML", "disable_web_page_preview": True},
            timeout=10,
        )
        ok = resp.status_code == 200
        print(f"[Telegram] {'✓' if ok else '✗'} {resp.status_code}")
        return ok
    except Exception as e:
        print(f"[Telegram] Error: {e}"); return False

def format_signal(s):
    sym = s.get("symbol", "?")
    sym_display = sym.replace("SECTOR:", "") if "SECTOR:" in sym else sym
    sentiment   = s.get("sentiment", "neutral")
    conviction  = s.get("conviction", 1)
    patterns    = s.get("patterns", [])
    amount      = s.get("amount")
    all_syms    = s.get("all_symbols", [])
    url         = s.get("url", "")

    pat_line    = f"\n📐 Pattern: <b>{' · '.join(patterns)}</b>" if patterns else ""
    amt_line    = f"\n💰 Value: <b>{amount}</b>" if amount else ""
    others      = [x for x in all_syms[1:4] if x != sym_display]
    extra_line  = f"\n📎 Also: {' · '.join(others)}" if others else ""
    url_line    = f"\n🔗 <a href='{url}'>Read more</a>" if url else ""
    date_line   = f"\n🕐 {s.get('published', '')[:16]}" if s.get("published") else ""

    return f"""{s.get('emoji','📈')} <b>NSE INDIA</b> | {SENT_EMOJI[sentiment]} {sentiment.upper()} | {CONV_BAR[conviction]} {s.get('conviction_label','?')}

<b>{sym_display}</b> — {s.get('company','')}
📌 {s.get('source','')}

{s.get('title','')}
{extra_line}{pat_line}{amt_line}{url_line}{date_line}

⚠️ Not financial advice | NSE/BSE""".strip()

def send_signal(signal):
    if signal.get("conviction", 1) < MIN_CONVICTION:
        return False
    return send_message(format_signal(signal))

def send_digest(signals, scan_n):
    if not signals: return
    high    = [s for s in signals if s["conviction"] == 3]
    bull    = [s for s in signals if s["sentiment"] == "bullish"]
    bear    = [s for s in signals if s["sentiment"] == "bearish"]
    top     = high[0] if high else signals[0]
    by_type = {}
    for s in signals:
        by_type[s["source"]] = by_type.get(s["source"], 0) + 1
    type_lines = "\n".join(f"  • {t}: {n}" for t, n in sorted(by_type.items(), key=lambda x: -x[1]))

    send_message(f"""🇮🇳 <b>NSE ALPHA — DAILY DIGEST #{scan_n}</b>

🔥 Top: <b>{top['symbol']}</b> — {top['title'][:70]}

📊 {len(signals)} signals | 🟢 {len(bull)} bullish | 🔴 {len(bear)} bearish
🏆 High conviction: {len(high)}

By type:
{type_lines}

⚠️ Not financial advice""")

def send_startup():
    send_message("""🇮🇳 <b>NSE Alpha Terminal — ONLINE</b>

Monitoring:
• 📈 NSE/BSE market news (ET, MC, BS)
• 🏦 RBI policy & macro data
• 💰 FII/DII daily flows (NSE API)
• ⚖️ SEBI orders & notices
• 📊 Earnings & quarterly results
• 🐋 Bulk & block deals
• 🎯 F&O ban list
• 📉 India bond yields (10yr G-Sec)
• 🇮🇳 Modi govt policy & schemes
• 📐 Technical patterns (breakouts, circuits)

Tracking: Nifty 50 + 30 mid/small caps + all SSF stocks
Scanning every 15 minutes via GitHub Actions.

<i>Zero cost. Live Indian market intelligence.</i>""")
