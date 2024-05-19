from typing import Any, Optional
from .DataBus import DataBus
from nle_library._types import ConnectCallback

class SerialDataBus(DataBus):
    def __init__(self, serialName: str, baud: int) -> None:
        """构造函数
        Args:
            serialName: 串口
            baud: 波特率
        """
        ...
    def setup(self, connectResultListener: Optional[ConnectCallback]) -> None:
        """启动连接
        Args:
            connectResultListener: 连接回调
        """
        ...
    def openSuccess(self) -> Any:
        """连接状态
        Returns:
            bool值
        """
        ...
    def close(self) -> None:
        """关闭串口"""
        ...

