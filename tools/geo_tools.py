"""
TDX 地理編碼工具模組

涵蓋：v1 Geocoding Coordinate↔Address 轉換（POST）

共 2 個工具
"""

from pydantic import Field
from mcp.types import ToolAnnotations

from app import mcp
from tools.base_tool import api_post


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, openWorldHint=True))
def geocode_address_to_coordinate(
    address: str = Field(description="地址字串 (e.g. '台北市中正區忠孝東路一段1號')"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """地址轉座標（正地理編碼）。"""
    return api_post("/v1/Geocoding/Address", {"Address": address}, service=service)


@mcp.tool(annotations=ToolAnnotations(readOnlyHint=False, openWorldHint=True))
def geocode_coordinate_to_address(
    lat: float = Field(description="緯度"),
    lon: float = Field(description="經度"),
    service: str = Field(default="basic", description="服務層級"),
) -> dict:
    """座標轉地址（逆地理編碼）。"""
    return api_post("/v1/Geocoding/Coordinate", {"Latitude": lat, "Longitude": lon}, service=service)
