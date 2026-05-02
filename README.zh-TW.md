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

### 從 PyPI 安裝

```bash
pip install mcp-tdx-meta
```

### 或 clone 後本地安裝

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
# 編輯 .env：
# TDX_CLIENT_ID=your_client_id
# TDX_CLIENT_SECRET=your_client_secret
```

### 啟動

```bash
python mcp_server.py
```

### Claude Code / Claude Desktop 整合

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

## 工具列表

本 server 提供 **32 個工具**，涵蓋 綜合服務（圖資/MaaS/地理編碼/共通資料/統計/氣象/異動） 範疇。

啟動 server 後可透過 MCP 的 `tools/list` 方法列舉，或參考 [`mcp_server.py`](mcp_server.py) 中匯入的模組。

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
