from typing import Any, Callable, List, Sequence, Union
from typing_extensions import TypedDict

# 协议帧原始数据
FrameData = Union[bytes, bytearray, Sequence[int]]

# 通用数据回调
DataCallback = Callable[..., Any]

# ZigBee 数据回调
ZigbeeDataCallback = Callable[[FrameData], Any]

# 连接状态回调
ConnectCallback = Callable[..., Any]

class NleResponse(TypedDict, total=False):
    """云平台通用响应"""

    Status: Union[int, bool]
    StatusCode: int
    Msg: str
    ErrorObj: Any
    ResultObj: Any

class NleResponseMeta(TypedDict, total=False):
    """响应公共字段"""

    Status: Union[int, bool]
    StatusCode: int
    Msg: str
    ErrorObj: Any

class SensorRealtimeItem(TypedDict):
    """实时数据项"""

    ApiTag: str
    RecordTime: str
    Value: Union[str, int, float]

class SensorRealtimeItemExtra(SensorRealtimeItem, total=False):
    """实时数据扩展项"""

    DeviceID: int
    DeviceId: int
    Name: str
    Unit: str

class SensorRealtimeResponse(NleResponseMeta):
    """实时数据响应"""

    ResultObj: List[SensorRealtimeItemExtra]

class SensorHistoryItem(TypedDict):
    """历史数据项"""

    ApiTag: str
    RecordTime: str
    Value: Union[str, int, float]

class SensorHistoryResponse(NleResponseMeta):
    """历史数据响应"""

    ResultObj: List[SensorHistoryItem]
