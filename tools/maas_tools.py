"""
TDX MaaS / 加值工具模組

涵蓋：
- v1 格上GoSmart 共享汽車
- v1 旅運規劃
- v2 加值資訊-公車 站間旅行時間/站站班表

共 5 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_gosmart_station(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="maas", description="服務層級"),
) -> dict:
    """取得格上GoSmart 共享汽車站點。"""
    return api_get("/v1/GoSmart/Station", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_gosmart_availability(
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="maas", description="服務層級"),
) -> dict:
    """取得格上GoSmart 共享汽車車輛即時可用狀態。"""
    return api_get("/v1/GoSmart/Availability", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_transit_route_plan(
    origin_lat: float = Field(description="起點緯度"),
    origin_lon: float = Field(description="起點經度"),
    dest_lat: float = Field(description="迄點緯度"),
    dest_lon: float = Field(description="迄點經度"),
    gc: int = Field(default=0, description="轉乘次數偏好 (0=最少轉乘, 1=最短時間)"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    service: str = Field(default="maas", description="服務層級"),
) -> dict:
    """公共運輸旅運規劃。提供OD座標取得建議路線。"""
    params = {
        "origin": f"{origin_lat},{origin_lon}",
        "destination": f"{dest_lat},{dest_lon}",
        "gc": str(gc),
    }
    return api_get("/v1/Transit/Route", service=service, params=params, top=top)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_bus_s2s_travel_time_advanced(
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得公車站間旅行時間（加值資訊）。"""
    suffix = f"/City/{city}" if city else ""
    return api_get(f"/v2/Bus/S2TravelTime{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_bus_s2s_timetable(
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得公車站站班表（加值資訊）。"""
    suffix = f"/City/{city}" if city else ""
    return api_get(f"/v2/Bus/S2STimetable{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
