"""
TDX GIS 圖資 / 空間查詢 / 運輸指標 工具模組

涵蓋：
- v2 GIS 基礎圖資 (道路網/節點/連結/Shape)
- v2 空間查詢 定位 / POI
- v1 運輸指標

共 10 個工具
"""

from typing import Optional

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_get


# ===========================================================================
# GIS 基礎圖資
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_gis_network(
    gis_type: str = Field(default="RoadNetwork", description="RoadNetwork/Node/Link/Shape"),
    city: Optional[str] = Field(default=None, description="縣市代碼"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得 GIS 道路網/節點/連結/線型。gis_type: RoadNetwork/Node/Link/Shape。"""
    path = f"/v2/GIS/{gis_type}"
    if city:
        path += f"/City/{city}"
    return api_get(path, service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_gis_basic(
    resource: str = Field(description="Authority/Operator/Provider/Version/DataVersion"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得 GIS 基本資訊。resource: Authority/Operator/Provider/Version/DataVersion。"""
    return api_get(f"/v2/GIS/Basic/{resource}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# 空間查詢 — 定位
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_spatial_locate(
    resource: str = Field(description="Coordinate/Link/Milepost/Road/Intersection/Section/RoadSection/Node/StationGroup/RoadFacility"),
    lat: Optional[float] = Field(default=None, description="緯度"),
    lon: Optional[float] = Field(default=None, description="經度"),
    dist: Optional[int] = Field(default=500, description="搜尋距離(公尺)"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="advanced", description="服務層級"),
) -> dict:
    """空間查詢 — 座標定位/路段/里程/路口/節點等。"""
    path = f"/v1/SpatialQuery/Locate/{resource}"
    params = {}
    if lat is not None and lon is not None:
        params["$spatialFilter"] = f"nearby({lat},{lon},{dist})"
    return api_get(path, service=service, params=params, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# 空間查詢 — POI
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_spatial_poi(
    poi_type: str = Field(description="GasStation/Parking/Facility/TaiwanTrip/ScenicSpot/Restaurant/Hotel"),
    lat: Optional[float] = Field(default=None, description="緯度"),
    lon: Optional[float] = Field(default=None, description="經度"),
    dist: Optional[int] = Field(default=500, description="搜尋距離(公尺)"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="advanced", description="服務層級"),
) -> dict:
    """空間查詢 — POI 興趣點。"""
    path = f"/v1/SpatialQuery/POI/{poi_type}"
    params = {}
    if lat is not None and lon is not None:
        params["$spatialFilter"] = f"nearby({lat},{lon},{dist})"
    return api_get(path, service=service, params=params, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)


# ===========================================================================
# 運輸指標
# ===========================================================================

@mcp.tool(annotations=ToolAnnotations(readOnlyHint=True, openWorldHint=True))
def get_transport_index(
    index_type: str = Field(default="CrossDomain", description="CrossDomain 或 Bus"),
    top: Optional[int] = Field(default=None, description="限制回傳筆數"),
    skip: Optional[int] = Field(default=None, description="跳過前N筆"),
    select: Optional[str] = Field(default=None, description="挑選欄位"),
    filter_expr: Optional[str] = Field(default=None, description="OData $filter"),
    orderby: Optional[str] = Field(default=None, description="OData $orderby"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """取得運輸指標。CrossDomain(跨域) 或 Bus(公車)。"""
    return api_get(f"/v1/TransportIndex/{index_type}", service=service, top=top, skip=skip, select=select, filter_expr=filter_expr, orderby=orderby)
