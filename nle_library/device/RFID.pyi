from typing import Any, List, Union

class RFID:
    @staticmethod
    def readSingleEpcFrame() -> bytes:
        """获取单个Epc（数据帧）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def isReadSingleEpcFrame(data: Union[bytes, bytearray, List[int]]) -> bool:
        """判断是否存在单个Epc（数据帧）
        Args:
            data: 数据
        Returns:
            bool值
        """
        ...
    @staticmethod
    def decodeReadSingleEpcFrame(data: Union[bytes, bytearray, List[int]]) -> Any:
        """解码读取单个Epc（数据帧）
        Args:
            data: 数据
        Returns:
            卡号
        """
        ...
    @staticmethod
    def readSingleEpcDataFrame(address: int, bufLen: int) -> bytes:
        """获取单个Epc数据（数据帧）
        Args:
            address: 地址
            bufLen: 长度
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def readSingleEpcData(data: Union[bytes, bytearray, List[int]]) -> Any:
        """读单个Epc数据
        Args:
            data: 数据
        Returns:
            epc值，buf数数
        """
        ...
    @staticmethod
    def writeSingleEpcDataFrame(address: int, buf: Union[bytes, bytearray, List[int], str]) -> bytes:
        """设置单个Epc号（数据帧）
        Args:
            address: 地址
            buf: 数据
        Returns:
            数据帧
        """
        ...

