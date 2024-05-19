from typing import List, Tuple, Union

class NLAllInOneSensor:
    @staticmethod
    def getDevAddressFrame() -> bytes:
        """获取设备地址（数据帧）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getPM25ValueFrame(address: int) -> bytes:
        """获取PM2.5（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getPM25Value(data: Union[bytes, bytearray, List[int]]) -> float:
        """获取PM2.5
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getBodyValueFrame(address: int) -> bytes:
        """获取人体（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getBodyValue(data: Union[bytes, bytearray, List[int]]) -> int:
        """获取人体
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getAirQualityValueFrame(address: int) -> bytes:
        """获取空气质量（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getAirQualityValue(data: Union[bytes, bytearray, List[int]]) -> float:
        """获取空气质量
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getTempHumiValueFrame(address: int) -> bytes:
        """获取温湿度（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getTempHumiValue(data: Union[bytes, bytearray, List[int]]) -> Tuple[float, float]:
        """获取温湿度
        Args:
            data: 数据
        Returns:
            温度、湿度
        """
        ...
    @staticmethod
    def getPressureValueFrame(address: int) -> bytes:
        """获取大气压力（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getPressureValue(data: Union[bytes, bytearray, List[int]]) -> float:
        """获取大气压力
        Args:
            data: 数据
        Returns:
            值
        """
        ...

