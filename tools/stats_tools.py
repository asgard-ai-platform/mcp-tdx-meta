"""
TDX 統計工具模組

涵蓋：
- 統計熱點-公車 (HeatMap Bus)
- 社經統計-人口/車輛
- 旅運統計

共 5 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_bus_heatmap(
    resource: str = Field(default="Route", description="Route/Stop/StopOfRoute/Schedule/DisplayStopOfRoute/RealTimeByFrequency/RealTimeNearStop/EstimatedTimeOfArrival/DailyTimetable"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得公車統計熱點資料。"""
    suffix = f"/City/{city}" if city else ""
    return api_get(f"/v2/Bus/HeatMap/{resource}{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_socioeconomic_population(
    year: Optional[int] = Field(default=None, description="年度"),
    county: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得社經統計-人口資料。"""
    path = "/v2/Statistics/Population"
    if year and county:
        path += f"/Year/{year}/County/{county}"
    elif year:
        path += f"/Year/{year}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_socioeconomic_vehicle(
    year: Optional[int] = Field(default=None, description="年度"),
    county: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得社經統計-車輛登記數。"""
    path = "/v2/Statistics/Vehicle"
    if year and county:
        path += f"/Year/{year}/County/{county}"
    elif year:
        path += f"/Year/{year}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_travel_statistics(
    stat_type: str = Field(default="Bus", description="Bus/Rail/Air/Ship/Freeway"),
    year: Optional[int] = Field(default=None, description="年度"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得旅運統計。"""
    path = f"/v2/Statistics/Travel/{stat_type}"
    if year:
        path += f"/Year/{year}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_bus_s2s_distance(
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得公車站間距離（加值資訊）。"""
    suffix = f"/City/{city}" if city else ""
    return api_get(f"/v2/Bus/S2SDistance{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
