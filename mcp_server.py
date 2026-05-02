#!/usr/bin/env python3
"""
mcp-tdx-meta — MCP Server (subset of TDX 運輸資料流通服務平臺)

Authentication: TDX_CLIENT_ID + TDX_CLIENT_SECRET environment variables
Source: https://tdx.transportdata.tw/
"""
import sys
import os

# Load .env from the server directory (must come before any settings import)
from pathlib import Path
_env_file = Path(__file__).parent / ".env"
if _env_file.exists():
    from dotenv import load_dotenv
    load_dotenv(_env_file)


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Trigger @mcp.tool registration
import tools.gis_tools  # noqa: F401
import tools.geo_tools  # noqa: F401
import tools.common_tools  # noqa: F401
import tools.maas_tools  # noqa: F401
import tools.change_log_tools  # noqa: F401
import tools.stats_tools  # noqa: F401
import tools.cwa_tools  # noqa: F401

from app import mcp


def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
