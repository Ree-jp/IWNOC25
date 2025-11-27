# Arista WiFi API 調査結果

## 1. Managed Devices API (Version 19)

**説明**: システムによって管理されるデバイスに関連するすべての操作を提供します。

### 主要エンドポイント

#### デバイス管理
- `GET /manageddevices/aps` - 管理デバイスの取得
- `POST /manageddevices` - 管理デバイスのインポート
- `PUT /manageddevices/aps/{macaddress}` - 管理デバイスの変更
- `DELETE /manageddevices/{macaddress}` - 管理デバイスの削除

#### バルク操作
- `GET /manageddevices/aps/bulk` - デバイス変更用テンプレートのダウンロード
- `PUT /manageddevices/aps/bulk` - CSVを使用したデバイスの変更

#### ファームウェア
- `GET /manageddevices/aps/availablefirmwares` - 利用可能なファームウェアバージョンの取得

#### 証明書管理
- `GET /manageddevices/aps/certificates/tags` - 証明書タグの取得
- `PUT /manageddevices/aps/certificates/{tagname}` - 特定タグのAP/デバイス証明書のアップロード/更新
- `DELETE /manageddevices/aps/certificates/{tagname}` - 特定タグのAP/デバイス証明書のリセット
- `GET /manageddevices/aps/{macaddress}/certificates/status` - AP/デバイスの証明書ステータスの表示
- `GET /manageddevices/aps/{macaddress}/certificates/{tagname}` - 特定タグのAP/デバイス証明書の表示

#### CSR (Certificate Signing Request)
- `POST /manageddevices/aps/csr/{tagname}` - 特定タグのCSR生成リクエスト
- `POST /manageddevices/aps/csr/{tagname}/download` - CSRダウンロードバンドル生成リクエストのトリガー
- `GET /manageddevices/aps/csr/status/{requestid}` - 進行中のCSRダウンロードバンドル生成リクエストのステータスをポーリング

#### 無線設定
- `GET /manageddevices/aps/radios` - WiFi無線の取得
- `GET /manageddevices/aps/radios/statistics/groupby` - 無線プロパティに基づく無線情報のグループ化
- `PUT /manageddevices/aps/{macaddress}/radios/{radioconfigid}` - 指定されたアクションで管理WiFi無線を更新

#### SSID/WLAN
- `GET /manageddevices/aps/ssids` - パフォーマンスデータに貢献するSSID
- `GET /manageddevices/aps/wlans` - SSIDプロファイルのモニタリングデータの取得

#### 統計情報
- `GET /manageddevices/aps/statistics/groupby` - 指定されたプロパティでグループ化された管理デバイスの取得
- `GET /manageddevices/aps/statistics/health` - APの使用率データの取得
- `GET /manageddevices/aps/statistics/health/buckets` - AP使用率のバケット取得
- `GET /manageddevices/aps/statistics/health/insights` - 管理デバイスの使用率インサイトの取得
- `GET /manageddevices/aps/statistics/health/percentiles` - パーセンタイル使用率値に関する統計の取得
- `GET /manageddevices/aps/statistics/traffic` - 管理デバイスのトラフィック統計の取得
- `GET /manageddevices/aps/statistics/trend` - 管理デバイスのパフォーマンストレンドの取得
- `GET /manageddevices/aps/{boxid}/statistics/channelmap/distribution` - チャネルマップチャートの取得
- `GET /manageddevices/aps/{boxid}/statistics/channeloccupancy/trend` - チャネル占有トレンドの取得
- `GET /manageddevices/aps/{boxid}/statistics/health` - APの平均CPUおよびメモリ使用率の統計の取得

#### VLAN
- `GET /manageddevices/aps/{macaddress}/vlans` - VLAN情報の取得
- `GET /manageddevices/aps/{macaddress}/missingvlans` - 指定された管理デバイスの欠落VLAN情報の取得

#### カスタム設定
- `GET /manageddevices/aps/{macaddress}/customizedsettings` - デバイスのカスタマイズ設定
- `PUT /manageddevices/aps/{macaddress}/customizedsettings` - デバイスのカスタマイズ設定

#### スナップショット
- `GET /manageddevices/aps/{macaddress}/snapshots` - MACアドレスに基づくAPボックスのスナップショット取得

#### 位置追跡
- `POST /manageddevices/locationtracking` - 管理デバイスの位置追跡プロセスの開始
- `GET /manageddevices/locationtracking/requests/{requestid}` - 管理デバイスの位置追跡プロセスのステータス/結果の取得
- `DELETE /manageddevices/locationtracking/requests/{requestid}` - 管理デバイスの既知の位置追跡プロセスの停止

#### その他
- `GET /manageddevices/aps/placeable` - 配置可能な管理デバイス
- `GET /manageddevices/aps/{boxid}/observingmanageddevices` - 観測している管理デバイスの取得
- `POST /manageddevices/aps/reboot` - 管理デバイスの再起動
- `POST /manageddevices/import` - ファイルアップロードによる管理デバイスのインポート

---

## 2. Clients API (Version 15)

**説明**: システム内のアクセスポイントに接続または表示されているクライアントデバイスの情報を提供します。このモジュールのAPIを使用して、クライアントデバイスの詳細情報を取得することもできます。

### 主要エンドポイント

#### クライアント一覧・情報
- `GET /clients` - クライアント一覧
- `GET /clients/visibleclients` - 表示可能なクライアントの取得
- `GET /clients/{macaddress}/snapshots` - クライアントスナップショット
- `PUT /clients/{macaddress}` - クライアントの変更
- `DELETE /clients/{macaddress}` - クライアントの削除

#### アプリケーション関連
- `GET /clients/applications` - 指定されたクライアントが使用するトップアプリケーションの取得
- `GET /clients/applicationusage/{stime}` - アプリケーションセッション使用データの取得
- `GET /clients/connectionsappusage/{applicationid}/{stime}` - クライアント接続アプリケーション使用

#### 接続情報
- `GET /clients/connectionlogs` - クライアント接続ログ
- `GET /clients/connections/{stime}` - クライアント接続スナップショット
- `GET /clients/{macaddress}/associationhistory` - クライアントの最近の関連付けのリストの取得
- `POST /clients/{macaddress}/disconnectrequest` - クライアントの切断

#### 統計情報
- `GET /clients/statistics/averagelatencies` - クライアント平均レイテンシ
- `GET /clients/statistics/groupby` - グループ別のクライアント取得
- `GET /clients/statistics/sorting` - ソートされたクライアントリスト
- `GET /clients/statistics/traffic` - クライアントトラフィック統計
- `GET /clients/statistics/trend` - クライアントトラフィック統計（トレンド）

#### バケット・分類
- `GET /clients/bucket` - 様々なパラメータに基づいてバケットに分離されたクライアントデータの取得

#### クライアント機能
- `GET /clients/capability/metadata` - クライアント機能メタデータ

#### スマートデバイスタイプ
- `GET /clients/smartdevicetypes` - スマートデバイスタイプ
- `PUT /clients/smartdevicetypes/{type}` - スマートデバイスタイプの追加
- `DELETE /clients/smartdevicetypes/{id}` - スマートデバイスタイプの削除

#### 位置追跡
- `POST /clients/locationtracking` - クライアントの位置追跡プロセスの開始
- `GET /clients/locationtracking/requests/{requestid}` - クライアントの位置追跡プロセスのステータス/結果の取得
- `DELETE /clients/locationtracking/requests/{requestid}` - クライアントの既知の位置追跡プロセスの停止

#### Google統合
- `GET /clients/googleintegration/syncedclientinfo` - 同期されたクライアント情報
- `PUT /clients/googleintegration/syncedclientinfo/{id}` - 同期されたクライアント情報の更新
- `GET /clients/googleintegration/syncedclientinfocsv` - 同期されたクライアント情報（CSV）

#### その他
- `GET /clients/{boxid}/observingdevices` - クライアントを観測しているデバイスの取得
- `GET /clients/{boxid}/observingmanageddevices` - クライアントを観測している管理デバイスの取得
- `GET /clients/{boxid}/recentlyprobedssids` - 最近プローブされたSSIDの取得
- `POST /clients/import` - ファイルアップロードによるクライアントのインポート

---

## 3. Access Points API (Version 13)

**説明**: システムによって表示および管理されるアクセスポイントに関するすべての情報を提供します。これらのAPを管理するための様々な操作もこのモジュールでサポートされています。

### 主要エンドポイント

#### AP一覧・情報
- `GET /aps` - アクセスポイント一覧
- `GET /aps/visibleaps` - 表示可能なアクセスポイントの取得
- `PUT /aps/{boxid}` - アクセスポイントの変更
- `DELETE /aps/{boxid}` - アクセスポイントの削除

#### 無線管理
- `DELETE /aps/bssids/{macaddress}/{protocol}` - アクセスポイント無線の削除

#### 統計情報
- `GET /aps/statistics/groupby` - プロパティでグループ化されたアクセスポイント

#### 位置追跡
- `POST /aps/locationtracking` - アクセスポイントの位置追跡プロセスの開始
- `GET /aps/locationtracking/requests/{requestid}` - アクセスポイントの位置追跡プロセスのステータス/結果の取得
- `DELETE /aps/locationtracking/requests/{requestid}` - アクセスポイントの既知の位置追跡プロセスの停止

#### マージ・分割
- `POST /aps/{boxid}/mergerequest` - アクセスポイントのマージ
- `POST /aps/{boxid}/splitrequest` - アクセスポイントの分割

#### その他
- `GET /aps/placeable` - 配置可能な未管理の認証済みデバイス
- `GET /aps/{boxid}/observingdevices` - アクセスポイントを観測しているデバイスの取得
- `GET /aps/{boxid}/recentlyassociatedclients` - アクセスポイントに最近関連付けられたクライアントの取得
- `POST /aps/import` - ファイルアップロードによるAPのインポート
- `DELETE /aps/inactiveauthorized` - 非アクティブな認証済みAPの削除

---

## API仕様

すべてのAPIはOpenAPI Specification 3.0 (OAS3)に準拠しており、各モジュールのページからOpenAPI仕様をダウンロードできます。

## ベースURL

すべてのAPIは `https://apihelp.wifi.arista.com` をベースURLとして使用します。

## 認証

APIの認証方法については、各APIエンドポイントの詳細ページで確認する必要があります。

## サポート

- 開発者サポート: support-wifi@arista.com
- 利用規約: https://www.arista.com/en/terms-of-use

---

## 取得可能なデータの詳細

### 1. Managed Devices API - `/manageddevices/aps` レスポンス例

このAPIから取得できる管理デバイスのデータ構造：

```json
{
  "previousLink": "null",
  "nextLink": "null",
  "totalCount": 0,
  "managedDevices": [
    {
      "boxId": 10,
      "name": "Vendor_00",
      "locationId": { "type": "locallocationid", "id": 2 },
      "macaddress": "88:B1:E1:12:7A:FF",
      "templateId": 80,
      "platformId": 25,
      "subPlatformId": 2,
      "softwareVersion": "13.0.2-28.1502",
      "groupId": 0,
      "parentGroupId": 0,
      "groupName": "SensorOnly",
      "deviceBootTime": 0,
      "vendorName": "Mojo",
      "firstDetectedTime": 1477661609000,
      "deviceMode": "AP",
      "templateName": "Template",
      "model": "C-75",
      "placed": false,
      "capability": 97,
      "monitoredVlanCount": 1234,
      "totalVlanCount": 12,
      "autoDynamicVlanIds": [0],
      "meshEnabled": false,
      "failSafeMode": false,
      "deviceNote": "Tag",
      "ipAddress": "10.10.1.10",
      "ipAddressList": "2607:f0d0:1002:51::4,2607:f0d0:1002:51::8,10.10.1.10",
      "numEthernetPorts": 2,
      "featureCapabilities": ["THREE_RADIO"],
      "active": false,
      "upgradeStatus": 4,
      "lastUpdateTime": 1737723351,
      "radios": [
        {
          "radioId": 5,
          "active": false,
          "noiseFloor": 0,
          "worstClientRssi": 0,
          "txPower": 0,
          "rfUtilization": 0,
          "capability": 0,
          "apMode": false,
          "operatingBand": "BAND_2_4_GHZ",
          "retryRate": 0,
          "upstreamUsage": 100,
          "downstreamUsage": 50,
          "wirelessInterfaces": [
            {
              "bssid": "00:11:74:D5:01:20",
              "ssid": "00:11:74:D5:01:20",
              "active": false,
              "numAssocClients": 30,
              "security": 1,
              "secAuth": 0,
              "secGCS": 0,
              "secPWCS": 0,
              "securitySettingFailureReason": 8,
              "protoCapability": "11ac",
              "encryption": "TKIP",
              "signalStrength": -12,
              "ssidProfileId": 1,
              "channel": 1,
              "channelWidth": 1
            }
          ],
          "channel": 1,
          "channelWidth": 1,
          "channelOffset": 1,
          "mcsSet11ac": 1,
          "beaconInterval": 4,
          "supportedRates": 100
        }
      ],
      "spectrumAnalysisState": "STOPPED",
      "interferenceClassifierState": "STOPPED",
      "ledStatus": "BLINK_ON",
      "quarantineStatus": "QUARANTINE_STATUS_OFF",
      "powerSource": "POE",
      "bleStatus": "NOT_AVAILABLE",
      "upSince": 1477661609000,
      "manuallyTagged": false,
      "deviceConfigStatus": "ACTIVE",
      "state": "ACTIVE",
      "cipCapable": true,
      "cipModeEnabled": true,
      "certActionError": false,
      "coordinates": { "xCordinate": 7.5, "yCordinate": 8.5 },
      "assocCount": 5,
      "meshInfo": {
        "meshId": 0,
        "uplink": {
          "macAddress": "88:B1:E1:12:7A:FF",
          "meshId": 4,
          "cost": 1244,
          "rssi": 5,
          "root": true,
          "boxId": 2
        }
      },
      "primaryWiredInterface": {
        "name": "eth0",
        "macaddress": "88:b1:e1:12:7a:ff",
        "switchName": "ATN-CORE-ALPHA.corp.aristanetworks.com",
        "switchPortId": "Ethernet35",
        "switchVendor": "Arista",
        "linkSpeed": 1000,
        "v4dhcpServerIp": "10.85.14.12",
        "v4defaultGateway": "10.86.56.1"
      },
      "healthStats": {
        "minCpuUtilization": 0,
        "maxCpuUtilization": 0,
        "avgCpuUtilization": 0,
        "minMemoryUtilization": 0,
        "maxMemoryUtilization": 0,
        "avgMemoryUtilization": 0
      },
      "firmwareVersionComplianceStatus": "NA",
      "missingVlansDetected": false,
      "apHeight": { "height": 12.5, "unit": "FEET" },
      "gpsData": {
        "latitude": 45.5,
        "longitude": 44.5,
        "height": 123.5
      }
    }
  ],
  "pagingSessionId": "string"
}
```

**主要なデータ項目：**
- **デバイス基本情報**: boxId, name, macaddress, model, vendorName, softwareVersion
- **位置情報**: locationId, coordinates, gpsData, apHeight
- **ネットワーク情報**: ipAddress, ipAddressList, primaryWiredInterface (スイッチ情報含む)
- **無線情報**: radios配列 (チャネル、帯域、パワー、使用率など)
- **ステータス情報**: active, deviceConfigStatus, upgradeStatus, quarantineStatus
- **メッシュ情報**: meshInfo (アップリンク/ダウンリンク情報)
- **ヘルス統計**: healthStats (CPU/メモリ使用率)
- **VLAN情報**: monitoredVlanCount, totalVlanCount, missingVlansDetected

### 2. Clients API - `/clients` レスポンス例

このAPIから取得できるクライアントのデータ構造：

```json
{
  "previousLink": "null",
  "nextLink": "null",
  "totalCount": 0,
  "clientList": [
    {
      "boxId": 10,
      "name": "Vendor_00",
      "locationId": { "type": "locallocationid", "id": 2 },
      "type": "string",
      "radios": [
        {
          "macaddress": "A1:B2:C3:D4:E5:F6",
          "active": false,
          "firstDetectedTime": 1393311910000,
          "upSince": 1393311910000,
          "signalStrength": -5000,
          "protocol": "A",
          "channel": 0,
          "quarantineStatus": "QUARANTINE_STATUS_OFF",
          "ssid": "TestSSID",
          "associatedAPName": "TestAP",
          "associatedApMac": "0A:2B:3C:4D:5E:6F",
          "assocManagedDeviceBoxId": 4,
          "uplinkDataRate": 145,
          "downlinkDataRate": 100,
          "uplinkUsage": 1440,
          "downlinkUsage": 1320,
          "retryRate": 20,
          "opMode": "OP_MODE_BSS",
          "capability": 0,
          "protoCapability": "b|g|n",
          "connectionStatus": 0,
          "riskStatus": 1,
          "failureCount": 2,
          "successCount": 54,
          "lastConnectionSuccessful": false,
          "clientConnectionSessionActive": true,
          "latestAssociatedAPName": "TestAP",
          "latestAssociatedSSID": "TestSSID",
          "latestAssociatedChannel": 0,
          "latestAssociatedProtocol": "A",
          "is2_4GhzActive": true,
          "is5GhzActive": true,
          "wifiCapability2_4Ghz": "WIFI_CAPABILITY_11N",
          "wifiCapability5Ghz": "WIFI_CAPABILITY_11AC",
          "spatialStream": 0,
          "channelWidth": ["string"]
        }
      ],
      "deviceNote": "DeviceTag",
      "ipAddress": "string",
      "activeStatus": false,
      "deviceCapability": 0,
      "manuallyTagged": false,
      "group": "AUTHORIZED",
      "userName": "Test",
      "vendorName": "Nokia",
      "vlanId": 101,
      "ipv6Addresses": ["string"],
      "security": 0,
      "secAuth": 0,
      "allowedSSIDs": ["string"],
      "role": "string",
      "manuallyClassified": false,
      "misbehaving": "NO",
      "googleAuthorizationStatus": "NOT_AVAILABLE",
      "sticky": false,
      "averageDataRate": 0,
      "osType": "string",
      "bestAP": "00:11:74:A3:A9:F0",
      "bestRssi": -128,
      "bandCapability": "UNKNOWN",
      "snr": 41,
      "channelContention": 27,
      "wifiInterference": 25,
      "nonWifiInterference": 1,
      "poorCoverage": true,
      "otherBss": 23,
      "poorPerformanceReasons": ["LOW_DATA_RATE"],
      "clientsBasedOnExperience": 0,
      "captivePortalAuthStatus": "NOT_APPLICABLE",
      "macAddress": "string",
      "deviceUpperMac": "string",
      "channels": [0],
      "authSurvMode": 0,
      "cipherGroup": "string",
      "cipherPair": "string",
      "cap802Dot11R": true,
      "cap802Dot11K": true,
      "cap802Dot11V": true,
      "cap802Dot11MC": true,
      "cap802Dot11W": true,
      "powersaveMode": "string",
      "securityType": "string",
      "banned": true,
      "bestSignalStrength": 0,
      "active": true,
      "mloMode": "NOT_AVAILABLE"
    }
  ]
}
```

**主要なデータ項目：**
- **クライアント基本情報**: boxId, name, macAddress, userName, vendorName, osType
- **接続情報**: associatedAPName, associatedApMac, ssid, channel, protocol
- **パフォーマンス指標**: 
  - uplinkDataRate, downlinkDataRate (データレート)
  - uplinkUsage, downlinkUsage (使用率)
  - retryRate (リトライ率)
  - snr (信号対雑音比)
  - channelContention (チャネル競合)
  - wifiInterference, nonWifiInterference (干渉)
- **接続品質**: 
  - signalStrength, bestRssi (信号強度)
  - poorCoverage (カバレッジ不良)
  - poorPerformanceReasons (パフォーマンス不良の理由)
- **セキュリティ情報**: security, secAuth, securityType, cipherPair
- **802.11機能**: cap802Dot11R/K/V/MC/W (Fast Roaming, Neighbor Report等)
- **接続履歴**: failureCount, successCount, lastConnectionSuccessful
- **ステータス**: activeStatus, banned, quarantineStatus, misbehaving

### 3. 主要なクエリパラメータ

#### Managed Devices API (`/manageddevices/aps`)
- **ページネーション**: startindex (デフォルト: 0), pagesize (デフォルト: 10), totalcountrequired
- **フィルタリング**: 
  - macaddress, name, model, vendorName
  - active, placed, quarantinestatus
  - softwareversion, upgradestatus
  - deviceConfigStatus, configPushStatus
  - locationid, groupname
- **ソート**: sortby (デフォルト: boxid), ascending (デフォルト: true)
- **詳細情報取得**: 
  - fetchradios (デフォルト: true) - 無線情報を含める
  - populatemeshinfo (デフォルト: false) - メッシュ情報を含める
  - populatewiredinterfaces (デフォルト: false) - 有線インターフェース情報を含める

#### Clients API (`/clients`)
- **ページネーション**: startindex (デフォルト: 0), pagesize (デフォルト: 10), totalcountrequired
- **フィルタリング**:
  - macaddress, devicename, vendorname
  - associatedap, ssid, ipaddress
  - activestatus, banned, sticky
  - protocol, channel, signalstrength
  - uplinkdatarate, downlinkdatarate
  - retryrate, ostype
- **ソート**: sortcolumn (デフォルト: boxId), sortascending (デフォルト: true)
- **時間範囲**: performancestarttime, performanceendtime (エポック形式)
- **履歴データ**: historicmanagedboxid, historicssid, historicfrequencyband

### 4. 統計・分析データ

#### Managed Devices統計
- **ヘルス統計**: CPU/メモリ使用率、パーセンタイル値
- **トラフィック統計**: 送受信トラフィック量
- **チャネル情報**: チャネルマップ分布、チャネル占有トレンド
- **グループ化**: プロパティ別のグループ化統計

#### Clients統計
- **平均レイテンシ**: クライアントの平均レイテンシ
- **トラフィック統計**: 送受信トラフィック量とトレンド
- **グループ化**: 様々なパラメータによるグループ化
- **アプリケーション使用**: トップアプリケーション、アプリケーションセッション使用データ

### 5. 総データ送信量（トラフィック統計）

総データ送信量やトラフィック統計を取得するためのエンドポイント：

#### Managed Devices トラフィック統計
**エンドポイント**: `GET /manageddevices/aps/statistics/traffic`

**パラメータ**:
- `boxid` (必須): デバイスのBox ID
- `fromtime`: 開始時刻（エポック形式、ミリ秒単位、デフォルト: -1）
- `totime`: 終了時刻（エポック形式、ミリ秒単位、デフォルト: -1）
- `locationid`: ロケーションID
- `type` (必須): パフォーマンストレンドのタイプ
- `ssid`: SSIDフィルタ（配列）
- `frequencyband`: 周波数帯域フィルタ（デフォルト: ANY）

**レスポンス形式**:
```json
{
  "samples": "List of samples for specific group",
  "totalCount": 1
}
```

**説明**: 指定された管理デバイスのトラフィック統計を取得します。時間範囲を指定することで、特定期間のトラフィックデータを取得できます。

#### Clients トラフィック統計
**エンドポイント**: `GET /clients/statistics/traffic`

**パラメータ**:
- `boxid`: クライアントデバイスのBox ID（デフォルト: -1）
- `fromtime`: 開始時刻（エポック形式、ミリ秒単位。指定しない場合は過去4時間、デフォルト: -1）
- `totime`: 終了時刻（エポック形式、ミリ秒単位。指定しない場合は過去4時間、デフォルト: -1）
- `locationid`: ロケーションID
- `type`: チャートタイプ
- `ssid`: SSIDフィルタ（配列）
- `frequencyband`: 周波数帯域フィルタ（デフォルト: ANY）

**レスポンス形式**:
```json
{
  "samples": "List of samples for specific group",
  "totalCount": 1
}
```

**説明**: 指定されたクライアントのトラフィック統計を取得します。時間範囲を指定しない場合は、過去4時間のデータが取得されます。

#### Clients トレンド統計
**エンドポイント**: `GET /clients/statistics/trend`

**パラメータ**: `/clients/statistics/traffic` と同じ

**説明**: クライアントのトラフィックトレンド統計を取得します。

#### クライアント基本情報からのトラフィックデータ

`GET /clients` エンドポイントからも、リアルタイムのトラフィック関連データを取得できます：

- **`uplinkDataRate`**: アップリンクデータレート（Mbps）
- **`downlinkDataRate`**: ダウンリンクデータレート（Mbps）
- **`uplinkUsage`**: アップリンク使用率（%）
- **`downlinkUsage`**: ダウンリンク使用率（%）
- **`averageDataRate`**: 平均データレート

これらの値は、クライアントの現在の接続状態におけるトラフィック情報を示します。

#### Managed Devices パフォーマンストレンド
**エンドポイント**: `GET /manageddevices/aps/statistics/trend`

**説明**: 管理デバイスのパフォーマンストレンドを取得します。トラフィック統計を含む時系列データを取得できます。

#### アプリケーション使用量データ

**エンドポイント**: `GET /clients/applications`

**説明**: クライアントが使用するトップアプリケーションとその使用量（バイト数）を取得できます。

**レスポンス例**（既存のコードから）:
```json
{
  "applicationId": 32,
  "applicationName": "TCP",
  "category": "Networking",
  "live15MinsUsage": 0,
  "applicationUsage": {
    "usage15Mins": 53580954,      // 15分間の使用量（バイト）
    "usage1Hour": 64135136,       // 1時間の使用量（バイト）
    "usage4Hours": 789152487      // 4時間の使用量（バイト）
  },
  "applicationUsagePercentage": {
    "usage15MinsPercentage": 9.1,
    "usage1HourPercentage": 5.84,
    "usage4HoursPercentage": 3.53
  }
}
```

**エンドポイント**: `GET /clients/applicationusage/{stime}`

**説明**: アプリケーションセッション使用データを取得します。`{stime}`は開始時刻（エポック形式）です。

#### 使用例

**クライアントの過去24時間のトラフィック統計を取得**:
```
GET /clients/statistics/traffic?boxid=123&fromtime=1700000000000&totime=1700086400000
```

**特定SSIDのクライアントトラフィック統計を取得**:
```
GET /clients/statistics/traffic?ssid=MySSID&fromtime=1700000000000&totime=1700086400000
```

**管理デバイスのトラフィック統計を取得**:
```
GET /manageddevices/aps/statistics/traffic?boxid=456&type=traffic&fromtime=1700000000000&totime=1700086400000
```

**アプリケーション別の使用量を取得**:
```
GET /clients/applications?boxid=123
```

**注意事項**:
- 時間範囲を指定しない場合、Clients APIは過去4時間のデータを返します
- Managed Devices APIでは、`type`パラメータが必須です
- トラフィック統計は時系列データとして返されるため、`samples`配列に複数のデータポイントが含まれます
- データの単位は、APIレスポンスのスキーマで確認する必要があります（通常はバイト数またはビット数）
- アプリケーション使用量は、15分、1時間、4時間の期間で集計されたバイト数として提供されます

### 6. その他の重要なデータ

- **位置追跡**: デバイス/クライアントの位置情報と追跡リクエスト
- **証明書管理**: AP/デバイスの証明書ステータスとタグ
- **VLAN情報**: モニタリング中のVLAN、検出されたVLAN、欠落VLAN
- **スナップショット**: 時系列でのデバイス/クライアント状態
- **接続ログ**: クライアントの接続履歴とログ

