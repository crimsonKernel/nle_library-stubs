from typing import Any, Callable, Optional, Union

from nle_library.databus.DataBus import DataBus

class ZigbeeConnector:
    def __init__(self, dataBus: DataBus, connectCallback: Optional[Callable[..., Any]]) -> None:
        """ZigBee 连接器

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

    def relay(self, serialNum: int, isOpen: Union[bool, int]) -> Any:
        """控制单路继电器

        Args:
            serialNum: 节点编号
            isOpen: 开关状态
        """
        ...

    def doubleRelay(self, serialNum: int, unitNum: int, isOpen: Union[bool, int]) -> Any:
        """控制双路继电器

        Args:
            serialNum: 节点编号
            unitNum: 通道号
            isOpen: 开关状态
        """
        ...

    def setDataReceivedHandler(self, callback: Callable[..., Any]) -> None:
        """设置数据监听

        Args:
            callback: 数据回调
        """
        ...
