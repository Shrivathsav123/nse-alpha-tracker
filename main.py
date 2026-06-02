#!/usr/bin/env python3
# main.py — NSE Alpha Terminal
import sys
from scanner import run_all_scans
from store import filter_new, save_signals, inc_count
from telegram_bot import send_signal, send_digest, send_startup
from config import MIN_CONVICTION

def main():
    if "--startup" in sys.argv:
        send_startup(); return

    scan_n     = inc_count()
    dry_run    = "--dry-run" in sys.argv
    print(f"[NSE] Scan #{scan_n}")

    signals    = run_all_scans()
    new        = filter_new(signals)
    print(f"[NSE] {len(new)} new signals")

    if not new: return

    save_signals(new)

    if dry_run:
        for s in new:
            print(f"  [{s['type']}] {s['symbol']} — {s['conviction_label']} — {s['title'][:60]}")
        return

    sent = 0
    for s in new:
        if send_signal(s): sent += 1

    if scan_n == 1 or scan_n % 4 == 0 or len(new) >= 3:
        send_digest(new, scan_n)

    print(f"[NSE] Done. {sent} alerts sent.")

if __name__ == "__main__":
    main()
