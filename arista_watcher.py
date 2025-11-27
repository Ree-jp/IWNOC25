import requests
import json
import time
import hashlib
from datetime import datetime

# ==========================================
# 設定
# ==========================================
# Arista CV-CUE設定
ARISTA_HOST_PREFIX = "awm17001-c4"
ARISTA_BASE_URL = f"https://{ARISTA_HOST_PREFIX}.srv.wifi.arista.com"
ARISTA_KEY_ID = "KEY-ATN569514-3423"
ARISTA_KEY_VALUE = ""

# ポーリング間隔（秒）- 細かくチェックして更新タイミングを見逃さないようにする
INTERVAL = 10

def get_session():
    session = requests.Session()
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
        return session
    except Exception as e:
        print(f"Login Failed: {e}")
        return None

def main():
    session = get_session()
    if not session:
        return

    app_url = f"{ARISTA_BASE_URL}/wifi/api/applications"
    
    print(f"Starting full-scan watcher. Polling every {INTERVAL} seconds...")
    print("Waiting for data changes...")
    print("-" * 80)

    last_data_map = {} # {app_name: usage_bytes}
    last_update_time = time.time()
    check_count = 0

    try:
        while True:
            now = datetime.now()
            now_str = now.strftime("%H:%M:%S")
            
            try:
                res = session.get(app_url)
                res.raise_for_status()
                data = res.json()
                
                app_list = []
                if isinstance(data, dict) and 'applications' in data:
                    app_list = data['applications']
                else:
                    app_list = data

                # 現在のデータをマップ化
                current_data_map = {}
                current_total_bytes = 0
                
                for app in app_list:
                    name = app.get("applicationName")
                    # usage15Mins を監視対象とする
                    usage = app.get('applicationUsage', {}).get('usage15Mins', 0)
                    
                    if usage > 0: # 0バイトのものは無視（ノイズ削減）
                        current_data_map[name] = usage
                        current_total_bytes += usage

                # 初回実行時
                if not last_data_map:
                    print(f"[{now_str}] Initial data loaded. Total Apps: {len(current_data_map)}, Total Bytes: {current_total_bytes:,.0f}")
                    last_data_map = current_data_map
                    last_update_time = time.time()
                    time.sleep(INTERVAL)
                    continue

                # 差分チェック
                changed_apps = []
                total_diff = 0
                
                for name, val in current_data_map.items():
                    last_val = last_data_map.get(name, 0)
                    if val != last_val:
                        diff = val - last_val
                        changed_apps.append((name, diff))
                        total_diff += diff

                # 変化があった場合のみ表示
                if changed_apps:
                    elapsed_since_last_change = time.time() - last_update_time
                    
                    print(f"[{now_str}] CHANGE DETECTED! (after {elapsed_since_last_change:.1f}s)")
                    print(f"  Changed Apps: {len(changed_apps)} / {len(current_data_map)}")
                    print(f"  Total Diff  : {total_diff:+,.0f} Bytes")
                    
                    # 上位の変化を表示（トップ5）
                    changed_apps.sort(key=lambda x: abs(x[1]), reverse=True)
                    print("  Top Changes:")
                    for name, diff in changed_apps[:5]:
                        print(f"    - {name}: {diff:+,.0f}")
                    
                    if len(changed_apps) > 5:
                        print(f"    ... and {len(changed_apps) - 5} more.")
                    
                    print("-" * 80)
                    
                    # 状態更新
                    last_data_map = current_data_map
                    last_update_time = time.time()
                else:
                    # 変化なし
                    print(f"[{now_str}] No changes detected.")

            except Exception as e:
                print(f"\n[{now_str}] Error: {e}")
                session = get_session() # 再接続トライ

            time.sleep(INTERVAL)

    except KeyboardInterrupt:
        print("\nStopped.")

if __name__ == "__main__":
    main()
