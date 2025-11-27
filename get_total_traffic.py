#!/usr/bin/env python3
"""
Arista WiFi API から全体の総トラフィック量を取得するスクリプト

【機能】
- アプリケーション使用量APIから総トラフィック量（バイト数）を取得
- クライアントのトラフィック統計を取得
- クライアントのリアルタイムデータを集計
- 期間を指定してデータを取得可能

【使用方法】
    # 仮想環境をアクティベート（推奨）
    source venv/bin/activate
    
    # 過去4時間のデータを取得（デフォルト）
    python get_total_traffic.py --hours 4
    
    # 過去24時間のデータを取得
    python get_total_traffic.py --hours 24
    
    # 特定の期間を指定
    python get_total_traffic.py --from-time "2024-01-01 00:00:00" --to-time "2024-01-01 23:59:59"
    
    # ロケーションIDを指定
    python get_total_traffic.py --hours 24 --location-id 1
    
    # JSON形式で出力
    python get_total_traffic.py --hours 24 --output json

【出力内容】
- 総トラフィック量（バイト数）- アプリケーション使用量ベース
- トップ10アプリケーションの使用量
- クライアント統計（総数、アクティブ数、使用率）
- トラフィック統計APIのデータ（利用可能な場合）

【注意事項】
- アプリケーション使用量は、過去15分/1時間/4時間の集計値です
- 指定期間が4時間を超える場合、4時間のデータが使用されます
- 認証情報はスクリプト内の設定を確認してください
"""

import requests
import json
import time
import argparse
from datetime import datetime, timedelta
from typing import Optional, Dict, List

# ==========================================
# 設定
# ==========================================
ARISTA_HOST_PREFIX = "awm17001-c4"
ARISTA_BASE_URL = f"https://{ARISTA_HOST_PREFIX}.srv.wifi.arista.com"
ARISTA_KEY_ID = "KEY-ATN569514-3423"
ARISTA_KEY_VALUE = ""

# APIバージョン
CLIENTS_API_VERSION = 15
MANAGED_DEVICES_API_VERSION = 19


def get_session():
    """Arista APIにログインしてセッションを取得"""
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
        print(f"ログイン失敗: {e}")
        return None


def parse_datetime(dt_str: str) -> int:
    """日時文字列をエポックタイムスタンプ（ミリ秒）に変換"""
    try:
        dt = datetime.strptime(dt_str, "%Y-%m-%d %H:%M:%S")
        return int(dt.timestamp() * 1000)
    except ValueError:
        raise ValueError(f"日時形式が不正です: {dt_str} (形式: YYYY-MM-DD HH:MM:SS)")


def get_all_clients(session: requests.Session, location_id: Optional[int] = None) -> List[Dict]:
    """すべてのクライアントを取得"""
    clients = []
    start_index = 0
    page_size = 100
    
    while True:
        url = f"{ARISTA_BASE_URL}/wifi/api/clients"
        params = {
            "startindex": start_index,
            "pagesize": page_size,
            "totalcountrequired": "true"
        }
        if location_id:
            params["locationid"] = location_id
        
        headers = {
            "Version": str(CLIENTS_API_VERSION)
        }
        
        try:
            res = session.get(url, params=params, headers=headers)
            res.raise_for_status()
            data = res.json()
            
            client_list = data.get("clientList", [])
            clients.extend(client_list)
            
            total_count = data.get("totalCount", 0)
            next_link = data.get("nextLink")
            
            if not next_link or len(clients) >= total_count:
                break
                
            start_index += page_size
            
        except Exception as e:
            print(f"クライアント取得エラー: {e}")
            break
    
    return clients


def get_client_traffic_statistics(
    session: requests.Session,
    from_time: int,
    to_time: int,
    location_id: Optional[int] = None,
    box_id: Optional[int] = None,
    traffic_type: Optional[str] = None
) -> Dict:
    """クライアントのトラフィック統計を取得"""
    url = f"{ARISTA_BASE_URL}/wifi/api/clients/statistics/traffic"
    params = {
        "fromtime": from_time,
        "totime": to_time
    }
    if location_id:
        params["locationid"] = location_id
    if box_id:
        params["boxid"] = box_id
    if traffic_type:
        params["type"] = traffic_type
    
    headers = {
        "Version": str(CLIENTS_API_VERSION)
    }
    
    try:
        res = session.get(url, params=params, headers=headers)
        res.raise_for_status()
        return res.json()
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 400:
            # 400エラーの詳細を表示
            try:
                error_detail = e.response.json()
                print(f"トラフィック統計取得エラー (400): {error_detail}")
            except:
                print(f"トラフィック統計取得エラー (400): {e.response.text}")
        else:
            print(f"トラフィック統計取得エラー ({e.response.status_code}): {e}")
        return {}
    except Exception as e:
        print(f"トラフィック統計取得エラー: {e}")
        return {}


def get_managed_device_traffic_statistics(
    session: requests.Session,
    box_id: int,
    from_time: int,
    to_time: int,
    location_id: Optional[int] = None,
    traffic_type: str = "traffic"
) -> Dict:
    """管理デバイスのトラフィック統計を取得"""
    url = f"{ARISTA_BASE_URL}/wifi/api/manageddevices/aps/statistics/traffic"
    params = {
        "boxid": box_id,
        "fromtime": from_time,
        "totime": to_time,
        "type": traffic_type
    }
    if location_id:
        params["locationid"] = location_id
    
    headers = {
        "Version": str(MANAGED_DEVICES_API_VERSION)
    }
    
    try:
        res = session.get(url, params=params, headers=headers)
        res.raise_for_status()
        return res.json()
    except Exception as e:
        print(f"デバイストラフィック統計取得エラー (boxid={box_id}): {e}")
        return {}


def get_all_managed_devices(session: requests.Session, location_id: Optional[int] = None) -> List[Dict]:
    """すべての管理デバイスを取得"""
    devices = []
    start_index = 0
    page_size = 100
    
    while True:
        url = f"{ARISTA_BASE_URL}/wifi/api/manageddevices/aps"
        params = {
            "startindex": start_index,
            "pagesize": page_size,
            "totalcountrequired": "true"
        }
        if location_id:
            params["locationid"] = location_id
        
        headers = {
            "Version": str(MANAGED_DEVICES_API_VERSION)
        }
        
        try:
            res = session.get(url, params=params, headers=headers)
            res.raise_for_status()
            data = res.json()
            
            device_list = data.get("managedDevices", [])
            devices.extend(device_list)
            
            total_count = data.get("totalCount", 0)
            next_link = data.get("nextLink")
            
            if not next_link or len(devices) >= total_count:
                break
                
            start_index += page_size
            
        except Exception as e:
            print(f"管理デバイス取得エラー: {e}")
            break
    
    return devices


def get_application_usage(session: requests.Session) -> Dict:
    """アプリケーション使用量を取得（総トラフィック量の計算に使用）"""
    url = f"{ARISTA_BASE_URL}/wifi/api/applications"
    
    try:
        res = session.get(url)
        res.raise_for_status()
        data = res.json()
        
        # レスポンス形式の確認
        if isinstance(data, dict) and 'applications' in data:
            app_list = data['applications']
        else:
            app_list = data if isinstance(data, list) else []
        
        return {
            "applications": app_list,
            "total_apps": len(app_list)
        }
    except Exception as e:
        print(f"アプリケーション使用量取得エラー: {e}")
        return {"applications": [], "total_apps": 0}


def calculate_total_bytes_from_applications(app_list: List[Dict], period: str = "usage4Hours") -> Dict:
    """アプリケーションリストから総バイト数を計算"""
    total_bytes = 0
    app_breakdown = {}
    
    # periodのマッピング
    period_map = {
        "15min": "usage15Mins",
        "1hour": "usage1Hour",
        "4hours": "usage4Hours"
    }
    
    usage_key = period_map.get(period, "usage4Hours")
    
    for app in app_list:
        app_name = app.get("applicationName", "Unknown")
        usage_info = app.get("applicationUsage", {})
        bytes_val = usage_info.get(usage_key, 0)
        
        if bytes_val > 0:
            total_bytes += bytes_val
            app_breakdown[app_name] = {
                "bytes": bytes_val,
                "category": app.get("category", "Unknown"),
                "percentage": app.get("applicationUsagePercentage", {}).get(f"{usage_key}Percentage", 0)
            }
    
    return {
        "total_bytes": total_bytes,
        "app_breakdown": app_breakdown,
        "period": period
    }


def calculate_total_traffic_from_clients(clients: List[Dict]) -> Dict:
    """クライアントリストから総トラフィック量を計算"""
    total_uplink_data_rate = 0
    total_downlink_data_rate = 0
    uplink_usage_sum = 0
    downlink_usage_sum = 0
    active_clients = 0
    clients_with_data = 0
    
    for client in clients:
        radios = client.get("radios", [])
        if not radios:
            continue
        
        client_has_traffic = False
        for radio in radios:
            uplink_usage = radio.get("uplinkUsage", 0)
            downlink_usage = radio.get("downlinkUsage", 0)
            uplink_data_rate = radio.get("uplinkDataRate", 0)  # Mbps
            downlink_data_rate = radio.get("downlinkDataRate", 0)  # Mbps
            
            if uplink_usage > 0 or downlink_usage > 0 or uplink_data_rate > 0 or downlink_data_rate > 0:
                client_has_traffic = True
                uplink_usage_sum += uplink_usage
                downlink_usage_sum += downlink_usage
                total_uplink_data_rate += uplink_data_rate
                total_downlink_data_rate += downlink_data_rate
                clients_with_data += 1
                break
        
        if client_has_traffic:
            active_clients += 1
    
    # 平均使用率を計算（異常値の合計ではなく）
    avg_uplink_usage = uplink_usage_sum / clients_with_data if clients_with_data > 0 else 0
    avg_downlink_usage = downlink_usage_sum / clients_with_data if clients_with_data > 0 else 0
    
    return {
        "total_uplink_data_rate_mbps": total_uplink_data_rate,
        "total_downlink_data_rate_mbps": total_downlink_data_rate,
        "avg_uplink_usage": avg_uplink_usage,
        "avg_downlink_usage": avg_downlink_usage,
        "total_uplink_usage_sum": uplink_usage_sum,  # デバッグ用
        "total_downlink_usage_sum": downlink_usage_sum,  # デバッグ用
        "active_clients": active_clients,
        "clients_with_data": clients_with_data,
        "total_clients": len(clients)
    }


def format_bytes(bytes_val: float) -> str:
    """バイト数を読みやすい形式にフォーマット"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes_val < 1024.0:
            return f"{bytes_val:.2f} {unit}"
        bytes_val /= 1024.0
    return f"{bytes_val:.2f} PB"


def main():
    parser = argparse.ArgumentParser(
        description="Arista WiFi APIから全体の総トラフィック量を取得",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用例:
  # 特定の期間を指定
  python get_total_traffic.py --from-time "2024-01-01 00:00:00" --to-time "2024-01-01 23:59:59"
  
  # ロケーションIDを指定
  python get_total_traffic.py --from-time "2024-01-01 00:00:00" --to-time "2024-01-01 23:59:59" --location-id 1
  
  # 過去N時間を指定
  python get_total_traffic.py --hours 24
  python get_total_traffic.py --hours 4  # デフォルト
        """
    )
    
    time_group = parser.add_mutually_exclusive_group(required=False)
    time_group.add_argument(
        "--from-time",
        type=str,
        help="開始時刻 (形式: YYYY-MM-DD HH:MM:SS)"
    )
    time_group.add_argument(
        "--hours",
        type=int,
        default=4,
        help="過去N時間のデータを取得 (デフォルト: 4)"
    )
    
    parser.add_argument(
        "--to-time",
        type=str,
        help="終了時刻 (形式: YYYY-MM-DD HH:MM:SS)。--from-time使用時は必須"
    )
    
    parser.add_argument(
        "--location-id",
        type=int,
        help="ロケーションID（オプション）"
    )
    
    parser.add_argument(
        "--output",
        type=str,
        choices=["json", "human"],
        default="human",
        help="出力形式 (デフォルト: human)"
    )
    
    args = parser.parse_args()
    
    # 時間範囲の計算（デフォルトは過去4時間）
    if args.from_time:
        if not args.to_time:
            parser.error("--to-time は --from-time 使用時に必須です")
        from_time = parse_datetime(args.from_time)
        to_time = parse_datetime(args.to_time)
    else:
        # --hoursが指定されていない場合はデフォルトで4時間
        hours = args.hours if args.hours else 4
        to_time = int(time.time() * 1000)  # 現在時刻（ミリ秒）
        from_time = to_time - (hours * 3600 * 1000)  # N時間前
    
    # セッション取得
    session = get_session()
    if not session:
        return
    
    print("=" * 80)
    print("Arista WiFi API - 総トラフィック量取得")
    print("=" * 80)
    print(f"期間: {datetime.fromtimestamp(from_time/1000)} ～ {datetime.fromtimestamp(to_time/1000)}")
    if args.location_id:
        print(f"ロケーションID: {args.location_id}")
    print("-" * 80)
    
    # アプリケーション使用量を取得（最も正確な総トラフィック量）
    print("\n[1/3] アプリケーション使用量を取得中...")
    app_data = get_application_usage(session)
    
    # 期間に応じて使用する期間を決定
    hours_diff = (to_time - from_time) / (1000 * 3600)  # 時間単位
    if hours_diff <= 0.25:  # 15分以下
        period = "15min"
        period_key = "usage15Mins"
    elif hours_diff <= 1:  # 1時間以下
        period = "1hour"
        period_key = "usage1Hour"
    else:  # 4時間以下
        period = "4hours"
        period_key = "usage4Hours"
    
    app_traffic = calculate_total_bytes_from_applications(
        app_data.get("applications", []),
        period
    )
    
    # クライアントのトラフィック統計を取得（オプション、エラーが発生しても続行）
    # 注意: Clients APIの/statistics/trafficエンドポイントでは、typeパラメータが必須ですが、
    #       APIドキュメントに有効な値が記載されていません。
    #       エラーが発生する可能性が高いため、このAPI呼び出しはスキップします。
    #       総トラフィック量はアプリケーション使用量APIから取得できます。
    print("\n[2/3] クライアントのトラフィック統計を取得中...")
    print("  (Clients APIの/statistics/trafficエンドポイントは、typeパラメータの有効値が")
    print("   ドキュメントに記載されていないため、スキップします。")
    print("   総トラフィック量はアプリケーション使用量APIから取得します。)")
    client_traffic = {}  # API呼び出しをスキップ
    
    # すべてのクライアントを取得してリアルタイムデータを集計
    print("\n[3/3] クライアント一覧を取得中...")
    clients = get_all_clients(session, args.location_id)
    print(f"取得したクライアント数: {len(clients)}")
    
    # クライアントのリアルタイムトラフィックデータを集計
    client_stats = calculate_total_traffic_from_clients(clients)
    
    # 結果の表示
    results = {
        "period": {
            "from": datetime.fromtimestamp(from_time/1000).isoformat(),
            "to": datetime.fromtimestamp(to_time/1000).isoformat(),
            "hours": hours_diff
        },
        "application_traffic": {
            "total_bytes": app_traffic["total_bytes"],
            "period_used": period,
            "app_count": len(app_traffic["app_breakdown"]),
            "top_apps": dict(list(sorted(
                app_traffic["app_breakdown"].items(),
                key=lambda x: x[1]["bytes"],
                reverse=True
            ))[:10])
        },
        "client_traffic_statistics": client_traffic,
        "client_realtime_stats": client_stats,
        "total_clients": len(clients)
    }
    
    if args.output == "json":
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        print("\n" + "=" * 80)
        print("結果")
        print("=" * 80)
        
        print(f"\n【総トラフィック量（アプリケーション使用量ベース）】")
        print(f"  期間: {period} ({hours_diff:.2f}時間)")
        print(f"  総データ量: {format_bytes(app_traffic['total_bytes'])}")
        print(f"  総データ量（バイト）: {app_traffic['total_bytes']:,}")
        print(f"  アプリケーション数: {len(app_traffic['app_breakdown'])}")
        
        # トップ10アプリケーションを表示
        sorted_apps = sorted(
            app_traffic["app_breakdown"].items(),
            key=lambda x: x[1]["bytes"],
            reverse=True
        )[:10]
        
        if sorted_apps:
            print(f"\n  トップ10アプリケーション:")
            for i, (app_name, app_info) in enumerate(sorted_apps, 1):
                bytes_val = app_info["bytes"]
                percentage = app_info.get("percentage", 0)
                category = app_info.get("category", "Unknown")
                print(f"    {i:2d}. {app_name:30s} | {format_bytes(bytes_val):>12s} | {percentage:6.2f}% | {category}")
        
        print(f"\n【クライアント統計（リアルタイム）】")
        print(f"  総クライアント数: {client_stats['total_clients']:,}")
        print(f"  アクティブクライアント数: {client_stats['active_clients']:,}")
        print(f"  データありクライアント数: {client_stats.get('clients_with_data', 0):,}")
        print(f"  平均アップリンク使用率: {client_stats.get('avg_uplink_usage', 0):.2f}%")
        print(f"  平均ダウンリンク使用率: {client_stats.get('avg_downlink_usage', 0):.2f}%")
        print(f"\n  注意: データレート（Mbps）は転送速度であり、総送信量ではありません。")
        print(f"        総送信量は上記の「総トラフィック量」を参照してください。")
        
        if client_traffic:
            samples = client_traffic.get("samples", [])
            total_count = client_traffic.get("totalCount", 0)
            print(f"\n【トラフィック統計データ（API）】")
            print(f"  サンプル数: {total_count}")
            if samples and isinstance(samples, list) and len(samples) > 0:
                print(f"  データポイント数: {len(samples)}")
            elif isinstance(samples, str):
                print(f"  データ: {samples}")
        
        print("\n" + "=" * 80)
        print("注意:")
        print("  - アプリケーション使用量は、過去15分/1時間/4時間の集計値です")
        print("  - 指定期間が4時間を超える場合、4時間のデータが使用されます")
        print("  - トラフィック統計APIのレスポンス構造は、APIバージョンによって異なる場合があります")
        print("  - 詳細なデータ構造を確認するには、--output json を使用してください")
        print("=" * 80)


if __name__ == "__main__":
    main()

