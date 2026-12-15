# mcp-tdx-meta

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdx-meta)](https://pypi.org/project/mcp-tdx-meta/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-tdx-meta)](https://pypi.org/project/mcp-tdx-meta/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-tdx-meta)](https://github.com/asgard-ai-platform/mcp-tdx-meta/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-tdx-meta/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-tdx-meta/actions/workflows/publish.yml)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

[TDX 運輸資料流通服務平臺](https://tdx.transportdata.tw/) MCP Server — **綜合服務（圖資/MaaS/地理編碼/共通資料/統計/氣象/異動）**。

TDX 綜合服務 — 圖資與索引、地理編碼、共通資料（業者、節假日）、MaaS 整合旅運、氣象（TDX 包裝 CWA）、統計、資料集異動記錄。共 32 個工具。

[English](README.md)

[Asgard AI Platform](https://github.com/asgard-ai-platform) 開源生態系的一部分。

## 使用情境

- **地址轉座標** — `Geocode address`
- **整合旅運規劃** — `Multi-modal trip planning`
- **業者清單** — `Operator catalog`

## 快速開始

### 安裝

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-tdx-meta.git
```

或 clone 後在本機安裝：

```bash
git clone https://github.com/asgard-ai-platform/mcp-tdx-meta.git
cd mcp-tdx-meta
uv venv && source .venv/bin/activate
uv pip install -e .
```

### 設定

1. 至 [TDX 註冊頁](https://tdx.transportdata.tw/register) 註冊會員
2. 進入「會員中心 → API 金鑰」取得 `Client ID` / `Client Secret`
3. 設定環境變數：

```bash
cp .env.example .env
# Edit .env:
# TDX_CLIENT_ID=your_client_id
# TDX_CLIENT_SECRET=your_client_secret
```

### 啟動

```bash
python mcp_server.py
```

### 搭配 Claude Code 使用

安裝後，以入口指令 `mcp-tdx-meta` 註冊 server：

```bash
claude mcp add --transport stdio tdx-meta -e TDX_CLIENT_ID=your_client_id -e TDX_CLIENT_SECRET=your_client_secret -- mcp-tdx-meta
```

### 搭配 Claude Desktop 使用

加入 `claude_desktop_config.json`：

```json
{
  "mcpServers": {
    "tdx-meta": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-tdx-meta.git", "mcp-tdx-meta"],
      "env": {
        "TDX_CLIENT_ID": "your_client_id",
        "TDX_CLIENT_SECRET": "your_client_secret"
      }
    }
  }
}
```

## 工具（32）

本 server 提供 **32 個工具**，涵蓋 綜合服務（圖資/MaaS/地理編碼/共通資料/統計/氣象/異動） 範疇。

啟動 server 後可透過 MCP 的 `tools/list` 方法列舉，或參考 [`mcp_server.py`](mcp_server.py) 中匯入的模組。

### Change Log (4)

| 工具 | 說明 |
|------|-------------|
| `get_bus_change_log_v2` | 取得公車異動紀錄。 |
| `get_rail_change_log` | 取得軌道異動紀錄。 |
| `get_ship_change_log` | 取得航運異動紀錄。 |
| `get_bike_change_log` | 取得自行車異動紀錄。 |

### Common (8)

| 工具 | 說明 |
|------|-------------|
| `get_common_pt_authority` | 取得公共運輸業管機關。 |
| `get_common_pt_provider` | 取得公共運輸資料提供者。 |
| `get_common_pt_operator` | 取得公共運輸營運業者。 |
| `get_common_road` | 取得道路共通資料。可選 resource 類型。 |
| `get_common_district` | 取得行政區劃資料。level: Municipality/Town/Village/District/County/TownVillage。 |
| `get_basic_authority` | 取得 TDX 整體業管機關。 |
| `get_basic_operator` | 取得 TDX 整體營運業者。 |
| `get_basic_provider` | 取得 TDX 資料提供者。 |

### Cwa (3)

| 工具 | 說明 |
|------|-------------|
| `get_cwa_graphql` | 執行 CWA 氣象資料開放鏈結 GraphQL 查詢。 |
| `get_weather_current` | 取得目前天氣觀測資料。 |
| `get_weather_forecast` | 取得天氣預報。resource: 24H/7D/14D。 |

### Geo (2)

| 工具 | 說明 |
|------|-------------|
| `geocode_address_to_coordinate` | 地址轉座標（正地理編碼）。 |
| `geocode_coordinate_to_address` | 座標轉地址（逆地理編碼）。 |

### Gis (5)

| 工具 | 說明 |
|------|-------------|
| `get_gis_network` | 取得 GIS 道路網/節點/連結/線型。gis_type: RoadNetwork/Node/Link/Shape。 |
| `get_gis_basic` | 取得 GIS 基本資訊。resource: Authority/Operator/Provider/Version/DataVersion。 |
| `get_spatial_locate` | 空間查詢 — 座標定位/路段/里程/路口/節點等。 |
| `get_spatial_poi` | 空間查詢 — POI 興趣點。 |
| `get_transport_index` | 取得運輸指標。CrossDomain(跨域) 或 Bus(公車)。 |

### Maas (5)

| 工具 | 說明 |
|------|-------------|
| `get_gosmart_station` | 取得格上GoSmart 共享汽車站點。 |
| `get_gosmart_availability` | 取得格上GoSmart 共享汽車車輛即時可用狀態。 |
| `get_transit_route_plan` | 公共運輸旅運規劃。提供OD座標取得建議路線。 |
| `get_bus_s2s_travel_time_advanced` | 取得公車站間旅行時間（加值資訊）。 |
| `get_bus_s2s_timetable` | 取得公車站站班表（加值資訊）。 |

### Stats (5)

| 工具 | 說明 |
|------|-------------|
| `get_bus_heatmap` | 取得公車統計熱點資料。 |
| `get_socioeconomic_population` | 取得社經統計-人口資料。 |
| `get_socioeconomic_vehicle` | 取得社經統計-車輛登記數。 |
| `get_travel_statistics` | 取得旅運統計。 |
| `get_bus_s2s_distance` | 取得公車站間距離（加值資訊）。 |

## 測試

```bash
# E2E 煙霧測試（需真實 TDX 憑證）
TDX_CLIENT_ID=xxx TDX_CLIENT_SECRET=yyy python tests/test_all_tools.py
```

## 授權

MIT — 詳見 [LICENSE](LICENSE)

## 相關套件

本 server 是一系列以情境為導向的 TDX MCP 之一：

- [mcp-tdx-bus](https://github.com/asgard-ai-platform/mcp-tdx-bus) — 公車與客運
- [mcp-tdx-rail](https://github.com/asgard-ai-platform/mcp-tdx-rail) — 軌道運輸
- [mcp-tdx-tourism](https://github.com/asgard-ai-platform/mcp-tdx-tourism) — 觀光
- [mcp-tdx-traffic](https://github.com/asgard-ai-platform/mcp-tdx-traffic) — 路況與路網
- [mcp-tdx-mobility](https://github.com/asgard-ai-platform/mcp-tdx-mobility) — 停車/單車/充電
- [mcp-tdx-airport](https://github.com/asgard-ai-platform/mcp-tdx-airport) — 航空航運
- [mcp-tdx-meta](https://github.com/asgard-ai-platform/mcp-tdx-meta) — 綜合服務（GIS/MaaS/Geocoding 等）
