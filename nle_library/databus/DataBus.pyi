from typing import Any
from nle_library._types import ConnectCallback, FrameData

class DataBus:
    def __init__(self) -> None:
        """构造函数"""
        ...
    def sendProtocol(self, data: FrameData) -> Any:
        """发送协议
        Args:
            data: 数据
        """
        ...
    def register_observer(self, observer: Any) -> None:
        """注册数据观察者
        Args:
            observer: 数据观察者
        """
        ...
    def remove_observer(self, observer: Any) -> None:
        """移除数据观察者
        Args:
            observer: 数据观察者
        """
        ...
    def notify_observers(self, data: FrameData) -> None:
        """通知数据观察者
        Args:
            data: 数据
        """
        ...
    def addObserverListener(self, connectorListener: ConnectCallback) -> None:
        """添加连接监听器
        Args:
            connectorListener: 监听器
        """
        ...
    def removeObserverListener(self, connectorListener: ConnectCallback) -> None:
        """移除连接监听器
        Args:
            connectorListener: 监听器
        """
        ...

