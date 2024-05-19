from typing import List, Union

class RGBLed:
    @staticmethod
    def controlRGB(red: int, green: int, blue: int, address: int) -> bytes:
        """控制RGB(数据帧)
        Args:
            red: r
            green: g
            blue: b
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def controlRGBOne(channel: int, value: int, address: int) -> bytes:
        """控制一路（数据帧）
        Args:
            channel: R、G、B通道（0~2）
            value: 值
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getRedValueFrame(address: int) -> bytes:
        """获取R值（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getRedValue(data: Union[bytes, bytearray, List[int]]) -> int:
        """获取R值
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getGreenValueFrame(address: int) -> bytes:
        """获取G值（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getGreenValue(data: Union[bytes, bytearray, List[int]]) -> int:
        """获取G值
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getBlueValueFrame(address: int) -> bytes:
        """获取B值（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getBlueValue(data: Union[bytes, bytearray, List[int]]) -> int:
        """获取G值
        Args:
            data: 数据
        Returns:
            值
        """
        ...

