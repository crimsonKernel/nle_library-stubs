from enum import Enum
from typing import Any, Callable, Optional

from nle_library._types import FrameData

class ObResult(Enum):
    """`DataObserver.receiveData` 的状态值"""

    ReadFrameDone = 0
    WaitingFrame = 1
    ClearReadBuf = 2

class DataObserver:
    def __init__(
        self,
        callback: Optional[Callable[..., Any]],
        timeout: Optional[float] = None,
        eventSetHandler: Optional[Callable[..., Any]] = None,
    ) -> None:
        """异步响应观察器

        Args:
            callback: 数据回调
            timeout: 超时时间
            eventSetHandler: 完成事件处理器
        """
        ...

    def receiveData(self, data: FrameData) -> ObResult:
        """写入一帧数据

        Args:
            data: 原始数据帧

        Returns:
            ObResult
        """
        ...

    def setRegistTime(self) -> None:
        """记录注册时间"""
        ...

    @staticmethod
    def wait(dataObserver: "DataObserver", timeout: Optional[float] = None) -> Any:
        """等待请求完成

        Args:
            dataObserver: 观察器
            timeout: 超时时间

        Returns:
            Any
        """
        ...
