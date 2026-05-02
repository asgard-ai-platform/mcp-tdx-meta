"""
TDX 氣象資訊 / CWA 工具模組

涵蓋：
- v1 CWA 氣象資料開放鏈結 (GraphQL)
- v2 Weather 氣象資訊

共 3 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get, api_graphql


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_cwa_graphql(
    query: str = Field(description="GraphQL 查詢語法"),
    service: str = Field(default="cwa", description="服務層級 (預設 cwa)"),
) -> dict:
    """執行 CWA 氣象資料開放鏈結 GraphQL 查詢。"""
    return api_graphql(query, service=service)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_weather_current(
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得目前天氣觀測資料。"""
    suffix = f"/City/{city}" if city else ""
    return api_get(f"/v2/Weather/Current{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_weather_forecast(
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    resource: str = Field(default="24H", description="24H/7D/14D"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得天氣預報。resource: 24H/7D/14D。"""
    suffix = f"/City/{city}" if city else ""
    return api_get(f"/v2/Weather/Forecast/{resource}{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
