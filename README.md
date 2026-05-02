# mcp-tdx-meta

[![PyPI version](https://img.shields.io/pypi/v/mcp-tdx-meta)](https://pypi.org/project/mcp-tdx-meta/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-tdx-meta)](https://pypi.org/project/mcp-tdx-meta/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub release](https://img.shields.io/github/v/release/asgard-ai-platform/mcp-tdx-meta)](https://github.com/asgard-ai-platform/mcp-tdx-meta/releases)
[![Publish to PyPI](https://github.com/asgard-ai-platform/mcp-tdx-meta/actions/workflows/publish.yml/badge.svg)](https://github.com/asgard-ai-platform/mcp-tdx-meta/actions/workflows/publish.yml)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

MCP Server for [TDX (Transport Data eXchange, 運輸資料流通服務平臺)](https://tdx.transportdata.tw/) — **Meta Services (GIS / MaaS / Geocoding / Common Data / Stats / Weather / Changelog)**.

Cross-cutting TDX services — GIS map data and indexes, geocoding, common reference data (operators, holidays), MaaS journey planning, weather (CWA via TDX), statistics, dataset change logs. 32 tools.

[繁體中文](README.zh-TW.md)

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform) open-source ecosystem.

## Use Cases

- **Geocode address** — `地址轉座標`
- **Multi-modal trip planning** — `整合旅運規劃`
- **Operator catalog** — `業者清單`

## Quick Start

### Install from PyPI

```bash
pip install mcp-tdx-meta
```

### Or clone and install locally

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

### Claude Code / Claude Desktop Integration

```json
{
  "mcpServers": {
    "tdx-meta": {
      "command": "python",
      "args": ["mcp_server.py"],
      "cwd": "/path/to/mcp-tdx-meta",
      "env": {
        "TDX_CLIENT_ID": "your_client_id",
        "TDX_CLIENT_SECRET": "your_client_secret"
      }
    }
  }
}
```

## Tools

This server exposes **32 tools** across the Meta Services (GIS / MaaS / Geocoding / Common Data / Stats / Weather / Changelog) domain.

Run the server and use `tools/list` MCP method to enumerate them, or see [`mcp_server.py`](mcp_server.py) for the imported modules.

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
