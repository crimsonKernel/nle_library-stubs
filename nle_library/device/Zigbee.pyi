from enum import Enum
from typing import Any, Tuple, Union

from nle_library._types import FrameData

class ZigbeeType(Enum):
    """已知的 ZigBee 设备类型"""

    TemHum = 1
    Body = 17
    Light = 33
    AirQuality = 34
    Gas = 35
    Fire = 36
    FourInput = 48

class Zigbee:
    """ZigBee 协议辅助类"""

    @staticmethod
    def deviceZigbeeFrame(data: FrameData) -> Any:
        """解析 ZigBee 数据帧

        Args:
            data: 原始数据帧

        Returns:
            Any
        """
        ...

    @staticmethod
    def getAirQualitySensorData(data: FrameData) -> float:
        """解析空气质量数据

        Args:
            data: 原始数据帧

        Returns:
            float
        """
        ...

    @staticmethod
    def getBodySensorData(data: FrameData) -> int:
        """解析人体存在数据

        Args:
            data: 原始数据帧

        Returns:
            int
        """
        ...

    @staticmethod
    def getFireSensorData(data: FrameData) -> int:
        """解析火焰数据

        Args:
            data: 原始数据帧

        Returns:
            int
        """
        ...

    @staticmethod
    def getFourInputSensorData(data: FrameData) -> Tuple[int, int, int, int]:
        """解析四路输入数据

        Args:
            data: 原始数据帧

        Returns:
            tuple[int, int, int, int]
        """
        ...

    @staticmethod
    def getGasSensorData(data: FrameData) -> float:
        """解析气体数据

        Args:
            data: 原始数据帧

        Returns:
            float
        """
        ...

    @staticmethod
    def getLightSensorData(data: FrameData) -> float:
        """解析光照数据

        Args:
            data: 原始数据帧

        Returns:
            float
        """
        ...

    @staticmethod
    def getOneRelayFrame(serialNum: int, channel: int, isOpen: Union[bool, int]) -> FrameData:
        """生成单路继电器帧

        Args:
            serialNum: 节点编号
            channel: 通道号
            isOpen: 开关状态

        Returns:
            FrameData
        """
        ...

    @staticmethod
    def getRelayFrame(serialNum: int, isCh1Open: Union[bool, int], isCh2Open: Union[bool, int]) -> FrameData:
        """生成双路继电器帧

        Args:
            serialNum: 节点编号
            isCh1Open: 通道 1 状态
            isCh2Open: 通道 2 状态

        Returns:
            FrameData
        """
        ...

    @staticmethod
    def getTempHumiSensorData(data: FrameData) -> Tuple[float, float]:
        """解析温湿度数据

        Args:
            data: 原始数据帧

        Returns:
            tuple[float, float]
        """
        ...

    @staticmethod
    def getZigbeeNodeInfo(data: FrameData) -> Tuple[int, Union[ZigbeeType, int]]:
        """解析节点信息

        Args:
            data: 原始数据帧

        Returns:
            tuple[int, ZigbeeType | int]
        """
        ...

    @staticmethod
    def isReadZigbeeFrame(data: FrameData) -> int:
        """判断数据帧状态

        Args:
            data: 原始数据帧

        Returns:
            int
        """
        ...

    @staticmethod
    def shouldDropZigbeeErrorFrame(data: FrameData) -> bool:
        """判断是否丢弃错误帧

        Args:
            data: 原始数据帧

        Returns:
            bool
        """
        ...
