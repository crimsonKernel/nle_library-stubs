from typing import Any, List, Union

class ModbusTcpDev:
    @staticmethod
    def getTCPIOTAddressFrame() -> bytes:
        """获取IoT采集器地址，Tcp模式（数据帧）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getTCPIOTAddress(data: Union[bytes, bytearray, List[int]]) -> int:
        """获取IoT采集器地址，TCP模式
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def setTCPIOTAddressFrame(oldAddress: int, address: int) -> bytes:
        """设置IoT采集器地址，TCP模式（数据帧）
        Args:
            oldAddress: 旧地址
            address: 新地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getTCPIOTAnalogInputFrame(address: int, channel: int) -> bytes:
        """获取IoT采集器VIN端口,TCP模式（数据帧）
        Args:
            address: 地址
            channel: AIN端口（0，2，4）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getTCPIOTAnalogInput(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取IoT采集器AIN端口,TCP模式
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getTCPIOTDigitalInputFrame(address: int) -> bytes:
        """获取IoT采集器DI口，TCP模式（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getTCPIOTDigitalInput(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取IoT采集器DI口，TCP模式
        Args:
            data: 数据
        Returns:
            8个DI值
        """
        ...
    @staticmethod
    def setTCPIOTDigitalOutputFrame(address: int, channel: int, isOpen: Union[bool, int]) -> bytes:
        """设置IoT采集器DO口，TCP模式（数据帧）
        Args:
            address: 地址
            channel: 通道（1~8）
            isOpen: 开True，关False
        Returns:
            数据帧
        """
        ...

