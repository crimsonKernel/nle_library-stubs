from typing import Any, List, Tuple, Union

class ModbusDev:
    @staticmethod
    def getCo2Value(data: Union[bytes, bytearray, List[int]]) -> float:
        """获取485二氧化碳值
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getCo2ValueFrame(address: int) -> bytes:
        """获取485二氧化碳(数据帧)
        Args:
            address: 设备地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getGpsAddress(data: Union[bytes, bytearray, List[int]]) -> int:
        """获取GPS地址
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getGpsAddressFrame() -> bytes:
        """获取GPS地址(数据帧)
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getGpsBps(data: Union[bytes, bytearray, List[int]]) -> int:
        """获取获取GPS Bps
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getGpsBpsFrame(address: int) -> bytes:
        """获取GPS Bps(数据帧)
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getGpsData(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取Gps数据
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getGpsDataFrame(address: int) -> bytes:
        """获取Gps数据(数据帧)
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getGpsOdd(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取Gps Odd数据
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getGpsOddFrame(address: int) -> bytes:
        """获取Gps Odd(数据帧)
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getGpsVersion(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取GPS版本
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getGpsVersionFrame(address: int) -> bytes:
        """获取GPS版本(数据帧)
        Args:
            address: 设备地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getIlluminance(data: Union[bytes, bytearray, List[int]]) -> float:
        """获取光照噪声的光照
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getIlluminanceFrame(address: int) -> bytes:
        """获取光照噪声的光照（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getLinkControlOutFrame(address: int, channel: int) -> bytes:
        """获取联动控制器OUT（数据帧）
        Args:
            address: 地址
            channel: 端口（0~3）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getLinkReadIn(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取联动控制器IN
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getLinkReadInFrame(address: int, channel: int) -> bytes:
        """获取联动控制器IN（数据帧）
        Args:
            address: 地址
            channel: 端口（0~3）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getLouverBoxTempHumiValue(data: Union[bytes, bytearray, List[int]]) -> Tuple[float, float]:
        """获取百叶箱温湿度值
        Args:
            data: 数据
        Returns:
            值（temp,humi）
        """
        ...
    @staticmethod
    def getLouverBoxTempHumiValueFrame(address: int) -> bytes:
        """获取百叶箱温湿度(数据帧)
        Args:
            address: 设备地址
        Returns:
            协议
        """
        ...
    @staticmethod
    def getMotorCtrlAddress(data: Union[bytes, bytearray, List[int]]) -> int:
        """获取电机控制器地址
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getMotorCtrlAddressFrame() -> bytes:
        """获取电机控制器地址（数据帧）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getMotorCtrlDirectFrame(address: int, channel: int) -> bytes:
        """获取电机控制器方向（数据帧）
        Args:
            address: ???
            channel: ???
        Returns:
            ???
        """
        ...
    @staticmethod
    def getMotorCtrlFreq(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取电机控制器频率
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getMotorCtrlFreqFrame(address: int, channel: int) -> bytes:
        """获取电机控制器频率（数据帧）
        Args:
            address: 地址
            channel: 通道（1~2）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getMotorCtrlGetDirect(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取电机控制器方向
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getMotorCtrlGetSpeed(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取电机控制器速度
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getMotorCtrlSpeedFrame(address: int, channel: int) -> bytes:
        """获取电机控制器速度（数据帧）
        Args:
            address: 地址
            channel: 通道（1~2）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getNoise(data: Union[bytes, bytearray, List[int]]) -> float:
        """获取光照噪声的噪声
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getNoiseFrame(address: int) -> bytes:
        """获取光照噪声的噪声（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getRTUIOTAnalogInput(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取IoT采集器AIN端口,RTU模式
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getRTUIOTAnalogInputFrame(address: int, channel: int) -> bytes:
        """获取IoT采集器VIN端口,RTU模式（数据帧）
        Args:
            address: 地址
            channel: AIN端口（0，2，4）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getRTUIOTDigitalInput(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取IoT采集器DI口，RTU模式
        Args:
            data: 数据
        Returns:
            8个DI值
        """
        ...
    @staticmethod
    def getRTUIOTDigitalInputFrame(address: int) -> bytes:
        """获取IoT采集器DI口，RTU模式（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def getUltrasonicAddress(data: Union[bytes, bytearray, List[int]]) -> int:
        """获取超声波地址
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getUltrasonicValue(data: Union[bytes, bytearray, List[int]]) -> float:
        """获取超声波值
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getUltrasonicValueFrame(address: int, readMode: int) -> bytes:
        """获取超声波值（数据帧）
        Args:
            address: 地址
            readMode: 读取模式
        Returns:
            数据值
        """
        ...
    @staticmethod
    def getWaterImmersionData(data: Union[bytes, bytearray, List[int]]) -> Any:
        """获取水浸数据
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def getWaterImmersionDataFrame(address: int) -> bytes:
        """获取水浸数据（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def readRTUIOTAddress(data: Union[bytes, bytearray, List[int]]) -> int:
        """获取IoT采集器地址，RTU模式
        Args:
            data: 数据
        Returns:
            值
        """
        ...
    @staticmethod
    def readRTUIOTAddressFrame() -> bytes:
        """获取IoT采集器地址，RTU模式（数据帧）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setCo2AddressFrame(oldAddress: int, address: int) -> bytes:
        """设置485二氧化碳地址(数据帧)
        Args:
            oldAddress: 旧的地址
            address: 新地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setGpsAddressFrame(oldAddress: int, address: int) -> bytes:
        """设置Gps地址(数据帧)
        Args:
            oldAddress: ???
            address: ???
        Returns:
            ???
        """
        ...
    @staticmethod
    def setGpsBpsFrame(address: int, baud: int) -> bytes:
        """设置Gps Bps（数据帧）
        Args:
            address: 地址
            baud: 波特率
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setIlluminanceNoiseAddress(oldAddress: int, address: int) -> bytes:
        """设置光照噪声地址（数据帧）
        Args:
            oldAddress: 旧地址
            address: 新地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setLinkAllOnOffFrame(address: int, isAllOn: Union[bool, int]) -> bytes:
        """设置联动控制器全开全关（数据帧）
        Args:
            address: 地址
            isAllOn: True开、False关
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setLinkControlOutFrame(address: int, channel: int, isOpen: Union[bool, int]) -> bytes:
        """设置联动控制器OUT（数据帧）
        Args:
            address: 地址
            channel: 端口（0~3）
            isOpen: True开、False关
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setLinkFlashOnOffFrame(address: int, isFlashOn: Union[bool, int]) -> bytes:
        """设置联动控制器闪闭闪开（数据帧）
        Args:
            address: 地址
            isFlashOn: True开、False关
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setMotorCtrlAddressFrame(address: int) -> bytes:
        """设置电机控制器地址（数据帧）
        Args:
            address: 地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setMotorCtrlBpsFrame(address: int, baud: int) -> bytes:
        """设置电机控制器波特率（数据帧）
        Args:
            address: 地址
            baud: 波特率
        Returns:
            ???
        """
        ...
    @staticmethod
    def setMotorCtrlDirectFrame(address: int, channel: int, direction: int) -> bytes:
        """设置电机控制器方向（数据帧）
        Args:
            address: 地址
            channel: 通道（1~2）
            direction: 方向（0~1）
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setMotorCtrlFreqFrame(address: int, channel: int, freq: Union[int, float]) -> bytes:
        """设置电机控制器频率（数据帧）
        Args:
            address: 地址
            channel: 通道（1~2）
            freq: 频率
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setMotorCtrlSpeedFrame(address: int, channel: int, speed: int) -> bytes:
        """设置电机控制器转速（数据帧）
        Args:
            address: 地址
            channel: 通道
            speed: 转速
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setMotorCtrlStopFrame(address: int, channel: int) -> bytes:
        """设置电机控制器刹车（数据帧）
        Args:
            address: 地址
            channel: 通道
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setRTUIOTDigitalOutputFrame(address: int, channel: int, isOpen: Union[bool, int]) -> bytes:
        """设置IoT采集器DO口，RTU模式（数据帧）
        Args:
            address: 地址
            channel: 通道
            isOpen: 开True，关False
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setUltrasonicAddressFrame(oldAddress: int, address: int) -> bytes:
        """设置超声波地址（数据帧）
        Args:
            oldAddress: 旧地址
            address: 新地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def writeRTUIOTAddressFrame(oldAddress: int, address: int) -> bytes:
        """设置IoT采集器地址，RTU模式（数据帧）
        Args:
            oldAddress: 旧地址
            address: 新地址
        Returns:
            数据帧
        """
        ...

