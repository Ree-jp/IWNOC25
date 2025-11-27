import requests
import json
import time
import sys
import hashlib

# ==========================================
# 設定エリア
# ==========================================

# New Relic設定
NR_ACCOUNT_ID = "4203422"
NR_LICENSE_KEY = "" # "Ingest - License" キー
NR_REGION = "US"

# Arista CV-CUE設定
ARISTA_HOST_PREFIX = "awm17001-c4" 
ARISTA_BASE_URL = f"https://{ARISTA_HOST_PREFIX}.srv.wifi.arista.com"
ARISTA_KEY_ID = "KEY-ATN569514-3423"
ARISTA_KEY_VALUE = ""

# チェック間隔（秒）
INTERVAL_SECONDS = 10

# ==========================================

def get_data_fingerprint(app_list):
    """アプリデータの指紋（ハッシュ）を作成"""
    data_map = {}
    for app in app_list:
        name = app.get("applicationName")
        usage = app.get('applicationUsage', {}).get('usage15Mins', 0)
        if usage > 0:
            data_map[name] = usage
    dump = json.dumps(data_map, sort_keys=True)
    return hashlib.md5(dump.encode('utf-8')).hexdigest()


def run_once(last_hash):
    session = requests.Session()
    
    # 1. Login
    login_url = f"{ARISTA_BASE_URL}/wifi/api/session/"
    login_payload = {
        "type": "apiKeyCredentials",
        "keyId": ARISTA_KEY_ID,
        "keyValue": ARISTA_KEY_VALUE,
        "timeout": 3600
    }
    
    try:
        res = session.post(login_url, json=login_payload)
        res.raise_for_status()
    except Exception as e:
        print(f"Login Failed: {e}")
        return last_hash

    # --------------------------------------
    # Fetch 1: Applications
    # --------------------------------------
    app_url = f"{ARISTA_BASE_URL}/wifi/api/applications"
    app_list = []
    try:
        res = session.get(app_url)
        res.raise_for_status()
        data = res.json()
        if isinstance(data, dict) and 'applications' in data:
            app_list = data['applications']
        else:
            app_list = data
    except Exception as e:
        print(f"App Fetch Failed: {e}")
        return last_hash


    # --------------------------------------
    # Change Detection (Apps)
    # --------------------------------------
    current_hash = get_data_fingerprint(app_list)
    
    if last_hash is not None and current_hash == last_hash:
        print("No app usage changes detected. Skipping ingestion.")
        return current_hash

    print("Changes detected! Processing data...")

    nr_events = []
    current_time_epoch = int(time.time())
    
    # --- Event Type 1: App Stats ---
    for app in app_list:
        usage_info = app.get('applicationUsage', {})
        bytes_val = usage_info.get('usage15Mins', 0)

        if bytes_val == 0: 
            continue

        event = {
            "eventType": "AristaAppStat",
            "appName": app.get("applicationName"), 
            "category": app.get("category"),
            "usageBytes": float(bytes_val),
            "period": "15Mins",
            "arista_host": ARISTA_HOST_PREFIX,
            "last_changed_at": current_time_epoch
        }
        nr_events.append(event)


    if not nr_events:
        print("No data to send.")
        return current_hash

    # Send to New Relic
    if NR_REGION == "EU":
        nr_url = f"https://insights-collector.eu01.nr-data.net/v1/accounts/{NR_ACCOUNT_ID}/events"
    else:
        nr_url = f"https://insights-collector.newrelic.com/v1/accounts/{NR_ACCOUNT_ID}/events"

    headers = {
        "Content-Type": "application/json",
        "X-Insert-Key": NR_LICENSE_KEY
    }

    print(f"Sending {len(nr_events)} events to New Relic...")
    try:
        res = requests.post(nr_url, headers=headers, data=json.dumps(nr_events))
        if res.status_code == 200:
            print("Success! Data sent to New Relic.")
        else:
            print(f"New Relic Error: {res.status_code} - {res.text}")
    except Exception as e:
        print(f"Send Failed: {e}")
        
    return current_hash

if __name__ == "__main__":
    print(f"Starting Smart Collector. Interval: {INTERVAL_SECONDS}s")
    last_hash = None
    
    try:
        while True:
            print(f"\n[{time.strftime('%H:%M:%S')}] Checking Arista...")
            last_hash = run_once(last_hash)
            time.sleep(INTERVAL_SECONDS)
            
    except KeyboardInterrupt:
        print("\nStopped by user.")
