# MCP TDX Meta

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdx-meta)](https://pypi.org/project/mcp-tdx-meta/)
[![Python versions](https://img.shields.io/pypi/pyversions/mcp-tdx-meta)](https://pypi.org/project/mcp-tdx-meta/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-tdx-meta)](https://github.com/asgard-ai-platform/mcp-tdx-meta/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-tdx-meta)](https://github.com/asgard-ai-platform/mcp-tdx-meta/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-tdx-meta)](https://github.com/asgard-ai-platform/mcp-tdx-meta/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-tdx-meta)](https://github.com/asgard-ai-platform/mcp-tdx-meta/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-tdx-meta/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-tdx-meta/actions/workflows/publish.yml)

[繁體中文](README.zh-TW.md)

MCP Server for [TDX (Transport Data eXchange, 運輸資料流通服務平臺)](https://tdx.transportdata.tw/) — **Meta Services (GIS / MaaS / Geocoding / Common Data / Stats / Weather / Changelog)**.

Cross-cutting TDX services — GIS map data and indexes, geocoding, common reference data (operators, holidays), MaaS journey planning, weather (CWA via TDX), statistics, dataset change logs. 32 tools.

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## What This Does

- **32 tools** exposed over MCP (stdio) that wrap the TDX (Transport Data eXchange) API
- Authenticates to TDX with OAuth2 client credentials (`TDX_CLIENT_ID` / `TDX_CLIENT_SECRET`)

### Use Cases

- **Geocode address** — `地址轉座標`
- **Multi-modal trip planning** — `整合旅運規劃`
- **Operator catalog** — `業者清單`

## Quick Start

### Install

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-tdx-meta.git
```

Or clone and install locally:

```bash
git clone https://github.com/asgard-ai-platform/mcp-tdx-meta.git
cd mcp-tdx-meta
uv venv && source .venv/bin/activate
uv pip install -e .
```

### Configure

1. Register at [TDX Portal](https://tdx.transportdata.tw/register)
2. Go to **會員中心 → API 金鑰** to obtain your `Client ID` / `Client Secret`
3. Set environment variables:

```bash
cp .env.example .env
# Edit .env:
# TDX_CLIENT_ID=your_client_id
# TDX_CLIENT_SECRET=your_client_secret
```

### Run

```bash
python mcp_server.py
```

### Use with Claude Code

After installing, register the server with the entry point `mcp-tdx-meta`:

```bash
claude mcp add --transport stdio tdx-meta -e TDX_CLIENT_ID=your_client_id -e TDX_CLIENT_SECRET=your_client_secret -- mcp-tdx-meta
```

### Use with Claude Desktop

Add to your `claude_desktop_config.json`:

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

## Tools (32)

This server exposes **32 tools** across the Meta Services (GIS / MaaS / Geocoding / Common Data / Stats / Weather / Changelog) domain.

Run the server and use `tools/list` MCP method to enumerate them, or see [`mcp_server.py`](mcp_server.py) for the imported modules.

### Change Log (4)

| Tool | Description |
|------|-------------|
| `get_bus_change_log_v2` | 取得公車異動紀錄。 |
| `get_rail_change_log` | 取得軌道異動紀錄。 |
| `get_ship_change_log` | 取得航運異動紀錄。 |
| `get_bike_change_log` | 取得自行車異動紀錄。 |

### Common (8)

| Tool | Description |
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

| Tool | Description |
|------|-------------|
| `get_cwa_graphql` | 執行 CWA 氣象資料開放鏈結 GraphQL 查詢。 |
| `get_weather_current` | 取得目前天氣觀測資料。 |
| `get_weather_forecast` | 取得天氣預報。resource: 24H/7D/14D。 |

### Geo (2)

| Tool | Description |
|------|-------------|
| `geocode_address_to_coordinate` | 地址轉座標（正地理編碼）。 |
| `geocode_coordinate_to_address` | 座標轉地址（逆地理編碼）。 |

### Gis (5)

| Tool | Description |
|------|-------------|
| `get_gis_network` | 取得 GIS 道路網/節點/連結/線型。gis_type: RoadNetwork/Node/Link/Shape。 |
| `get_gis_basic` | 取得 GIS 基本資訊。resource: Authority/Operator/Provider/Version/DataVersion。 |
| `get_spatial_locate` | 空間查詢 — 座標定位/路段/里程/路口/節點等。 |
| `get_spatial_poi` | 空間查詢 — POI 興趣點。 |
| `get_transport_index` | 取得運輸指標。CrossDomain(跨域) 或 Bus(公車)。 |

### Maas (5)

| Tool | Description |
|------|-------------|
| `get_gosmart_station` | 取得格上GoSmart 共享汽車站點。 |
| `get_gosmart_availability` | 取得格上GoSmart 共享汽車車輛即時可用狀態。 |
| `get_transit_route_plan` | 公共運輸旅運規劃。提供OD座標取得建議路線。 |
| `get_bus_s2s_travel_time_advanced` | 取得公車站間旅行時間（加值資訊）。 |
| `get_bus_s2s_timetable` | 取得公車站站班表（加值資訊）。 |

### Stats (5)

| Tool | Description |
|------|-------------|
| `get_bus_heatmap` | 取得公車統計熱點資料。 |
| `get_socioeconomic_population` | 取得社經統計-人口資料。 |
| `get_socioeconomic_vehicle` | 取得社經統計-車輛登記數。 |
| `get_travel_statistics` | 取得旅運統計。 |
| `get_bus_s2s_distance` | 取得公車站間距離（加值資訊）。 |

## Testing

```bash
# E2E smoke test (requires real TDX credentials)
TDX_CLIENT_ID=xxx TDX_CLIENT_SECRET=yyy python tests/test_all_tools.py
```

## License

MIT — see [LICENSE](LICENSE)

## See Also

This server is one of several [scenario-focused TDX MCPs](https://github.com/asgard-ai-platform):

- [mcp-tdx-bus](https://github.com/asgard-ai-platform/mcp-tdx-bus) — 公車與客運
- [mcp-tdx-rail](https://github.com/asgard-ai-platform/mcp-tdx-rail) — 軌道運輸
- [mcp-tdx-tourism](https://github.com/asgard-ai-platform/mcp-tdx-tourism) — 觀光
- [mcp-tdx-traffic](https://github.com/asgard-ai-platform/mcp-tdx-traffic) — 路況與路網
- [mcp-tdx-mobility](https://github.com/asgard-ai-platform/mcp-tdx-mobility) — 停車/單車/充電
- [mcp-tdx-airport](https://github.com/asgard-ai-platform/mcp-tdx-airport) — 航空航運
- [mcp-tdx-meta](https://github.com/asgard-ai-platform/mcp-tdx-meta) — 綜合服務（GIS/MaaS/Geocoding 等）
