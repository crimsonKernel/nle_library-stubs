from typing import Any, Callable, Optional

from nle_library.databus.DataBus import DataBus

class RfidConnector:
    def __init__(self, dataBus: DataBus, connectCallback: Optional[Callable[..., Any]]) -> None:
        """RFID 连接器

        Args:
            dataBus: 数据总线
            connectCallback: 连接回调
        """
        ...

    def isRunning(self) -> bool:
        """获取连接状态

        Returns:
            bool
        """
        ...

    def readSingleEpc(self) -> Any:
        """读取 EPC

        Returns:
            Any
        """
        ...

    def sendSingleEpc(self) -> Any:
        """发送 EPC 读取指令"""
        ...

    def setDataReceivedHandler(self, callback: Callable[..., Any]) -> None:
        """设置数据监听

        Args:
            callback: 数据回调
        """
        ...
