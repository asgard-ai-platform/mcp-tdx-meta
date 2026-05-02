"""
TDX 公共運輸異動檔工具模組

涵蓋：v2 Bus/Rail/Ship/Bike ChangeLog

共 4 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_bus_change_log_v2(
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    resource: str = Field(default="Route", description="Route/Stop/Schedule/RealTimeByFrequency/RealTimeNearStop/EstimatedTimeOfArrival"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得公車異動紀錄。"""
    suffix = f"/City/{city}" if city else ""
    return api_get(f"/v2/Bus/ChangeLog/{resource}{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_rail_change_log(
    rail_type: str = Field(default="TRA", description="TRA/THSR/Metro"),
    resource: str = Field(default="Station", description="Station/Schedule/LiveBoard/TrainDelay 等"),
    metro_system: Optional[str] = Field(default=None, description="捷運系統代碼（Metro 用）"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得軌道異動紀錄。"""
    if rail_type == "Metro" and metro_system:
        path = f"/v2/Rail/Metro/ChangeLog/{resource}/{metro_system}"
    else:
        path = f"/v2/Rail/{rail_type}/ChangeLog/{resource}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_ship_change_log(
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    resource: str = Field(default="Route", description="Route/Stop/Schedule 等"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得航運異動紀錄。"""
    suffix = f"/City/{city}" if city else ""
    return api_get(f"/v2/Ship/ChangeLog/{resource}{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_bike_change_log(
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    resource: str = Field(default="Station", description="Station/Availability"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得自行車異動紀錄。"""
    suffix = f"/City/{city}" if city else ""
    return api_get(f"/v2/Bike/ChangeLog/{resource}{suffix}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
