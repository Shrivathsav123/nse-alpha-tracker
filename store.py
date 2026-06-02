# store.py
import json, os, hashlib
from datetime import datetime, timedelta

DATA_DIR     = "data"
SIGNALS_FILE = f"{DATA_DIR}/nse_history.json"
DEDUP_FILE   = f"{DATA_DIR}/nse_seen.json"
COUNT_FILE   = f"{DATA_DIR}/nse_count.txt"

def _load(f, d):
    try:
        if os.path.exists(f): return json.load(open(f))
    except: pass
    return d

def _save(f, d):
    os.makedirs(DATA_DIR, exist_ok=True)
    json.dump(d, open(f, "w"), indent=2)

def key(s):
    raw = f"{s.get('symbol','')}-{s.get('title','')[:50]}".lower()
    return hashlib.md5(raw.encode()).hexdigest()[:12]

def filter_new(signals):
    seen  = _load(DEDUP_FILE, {})
    now   = datetime.utcnow().isoformat()
    cut   = (datetime.utcnow() - timedelta(hours=48)).isoformat()
    seen  = {k: v for k, v in seen.items() if v > cut}
    fresh = [s for s in signals if key(s) not in seen]
    for s in fresh: seen[key(s)] = now
    _save(DEDUP_FILE, seen)
    return fresh

def save_signals(signals):
    hist = _load(SIGNALS_FILE, [])
    _save(SIGNALS_FILE, [{"savedAt": datetime.utcnow().isoformat(), **s} for s in signals] + hist[:500])

def load_signals(limit=200):
    return _load(SIGNALS_FILE, [])[:limit]

def get_count():
    try: return int(open(COUNT_FILE).read().strip())
    except: return 0

def inc_count():
    n = get_count() + 1
    os.makedirs(DATA_DIR, exist_ok=True)
    open(COUNT_FILE, "w").write(str(n))
    return n
