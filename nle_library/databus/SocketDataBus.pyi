from typing import Any, Optional
from .DataBus import DataBus
from nle_library._types import ConnectCallback

class SocketDataBus(DataBus):
    def __init__(self, ip: str, port: int) -> None:
        """构造函数
        Args:
            ip: IP地址
            port: 端口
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
        """关闭Socket"""
        ...

