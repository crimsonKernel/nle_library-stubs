from typing import Any, Optional, Union

from nle_library.common.DataObserver import DataObserver
from nle_library.databus.DataBus import DataBus
from nle_library._types import ConnectCallback, DataCallback, ZigbeeDataCallback

class GenericConnector:
    def __init__(self, dataBus: DataBus, connectCallback: Optional[ConnectCallback] = None) -> None:
        """通用设备连接器

        Args:
            dataBus: 数据总线
            connectCallback: 连接回调
        """
        ...

    def readSingleEpc(self, callback: Optional[DataCallback] = None, timeout: Optional[float] = None) -> DataObserver:
        """读取 EPC。

        Args:
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def writeSingleEpcData(self, address: int, dataStr: str, callback: Optional[DataCallback] = None, timeout: float = 0.5) -> DataObserver:
        """写入 EPC 数据。

        Args:
            address: 地址。
            dataStr: 数据内容。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def readSingleEpcData(self, address: int, callback: Optional[DataCallback] = None, timeout: float = 0.5) -> DataObserver:
        """读取 EPC 数据。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendAllInOneGetAddress(self, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取多合一地址。

        Args:
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendAllInOnePM25(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取多合一 PM2.5。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendAllInOneBody(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取多合一人体数据。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendAllInOneAirQuality(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取多合一空气质量。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendAllInOneTempHum(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取多合一温湿度。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendAllInOnePressure(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取多合一气压。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendLouverBoxValue(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取百叶箱数据。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendSet485Co2Adress(self, oldAddress: int, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置 485 CO2 地址。

        Args:
            oldAddress: 原地址。
            address: 新地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendGet485Co2Value(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 485 CO2 数据。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendGPSVersion(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 GPS 版本。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendGPSAddress(self, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 GPS 地址。

        Args:
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendGPSBps(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 GPS 波特率。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendGPSOdd(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 GPS 校验位。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendGetGPSData(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 GPS 数据。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendSetGPSAddress(self, oldAddress: int, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置 GPS 地址。

        Args:
            oldAddress: 原地址。
            address: 新地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendSetGPSBps(self, address: int, baud: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置 GPS 波特率。

        Args:
            address: 地址。
            baud: 波特率。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendWaterImmersion(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取水浸数据。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendUltrasonicValue(self, address: int, readMode: int = 0, callback: Optional[DataCallback] = None, timeout: float = 0.5) -> DataObserver:
        """读取超声波数据。

        Args:
            address: 地址。
            readMode: 读取模式。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendUltrasonicSetAddress(self, oldAddress: int, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置超声波地址。

        Args:
            oldAddress: 原地址。
            address: 新地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendLedScreenText(self, address: int, x: int, y: int, textSize: int, textColor: int, txt: str, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置 LED 文本。

        Args:
            address: 地址。
            x: X 坐标。
            y: Y 坐标。
            textSize: 字号。
            textColor: 颜色值。
            txt: 文本内容。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendLedClearScreen(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """清空 LED 屏幕。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendLedScreenWindow(self, address: int, x: int, y: int, width: int, height: int, txt: str, clear: int, effect: int, speed: int, stay: int, textSize: int, textColor: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置 LED 窗口文本。

        Args:
            address: 地址。
            x: X 坐标。
            y: Y 坐标。
            width: 宽度。
            height: 高度。
            txt: 文本内容。
            clear: 清屏标记。
            effect: 特效编号。
            speed: 播放速度。
            stay: 停留时间。
            textSize: 字号。
            textColor: 颜色值。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendLedDeleteWindow(self, address: int, winId: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """删除 LED 窗口。

        Args:
            address: 地址。
            winId: 窗口 ID。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendEleBate(self, address: int, baud: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置电机控制器波特率。

        Args:
            address: 地址。
            baud: 波特率。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendEleGetAddress(self, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取电机控制器地址。

        Args:
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendEleSetAddress(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置电机控制器地址。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendEleGetFrequency(self, address: int, channel: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取电机频率。

        Args:
            address: 地址。
            channel: 通道。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendEleSetFrequency(self, address: int, channel: int, freq2pwm: Union[int, float], callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置电机频率。

        Args:
            address: 地址。
            channel: 通道。
            freq2pwm: 频率值。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendEleGetDirection(self, address: int, channel: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取电机方向。

        Args:
            address: 地址。
            channel: 通道。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendEleSetDirection(self, address: int, channel: int, direction: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置电机方向。

        Args:
            address: 地址。
            channel: 通道。
            direction: 方向值。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendEleGetSpeed(self, address: int, channel: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取电机速度。

        Args:
            address: 地址。
            channel: 通道。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendEleSetSpeed(self, address: int, channel: int, speed: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置电机速度。

        Args:
            address: 地址。
            channel: 通道。
            speed: 速度值。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendEleStop(self, address: int, channel: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """停止电机。

        Args:
            address: 地址。
            channel: 通道。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendLinkControlOut(self, address: int, channel: int, isOpen: Union[bool, int], callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置联动输出。

        Args:
            address: 地址。
            channel: 通道。
            isOpen: 开关状态。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendLinkReadIn(self, address: int, channel: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取联动输入。

        Args:
            address: 地址。
            channel: 通道。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendLinkReadOut(self, address: int, channel: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取联动输出。

        Args:
            address: 地址。
            channel: 通道。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendLinkFlashOnOff(self, address: int, isFlashOn: Union[bool, int], callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置联动闪烁。

        Args:
            address: 地址。
            isFlashOn: 开关状态。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendLinkAllOnOff(self, address: int, isAllOn: Union[bool, int], callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置联动总开关。

        Args:
            address: 地址。
            isAllOn: 开关状态。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendSetIlluminanceNoiseAddress(self, oldAddress: int, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置光照噪声模块地址。

        Args:
            oldAddress: 原地址。
            address: 新地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendGetIlluminance(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取光照值。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendGetNoise(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取噪声值。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def zigbeeControl(self, serialNum: int, isCh1Open: Union[bool, int], isCh2Open: Union[bool, int]) -> DataObserver:
        """控制 ZigBee 双路继电器。

        Args:
            serialNum: 节点编号。
            isCh1Open: 通道 1 状态。
            isCh2Open: 通道 2 状态。

        Returns:
            DataObserver。

        示例:
            observer = connector.zigbeeControl(4097, 1, 0)
        """
        ...

    def zigbeeControlOne(self, serialNum: int, channel: int, isOpen: Union[bool, int]) -> DataObserver:
        """控制 ZigBee 单路继电器。

        Args:
            serialNum: 节点编号。
            channel: 通道号。
            isOpen: 开关状态。

        Returns:
            DataObserver。
        """
        ...

    def setZigbeeDataListener(self, callback: ZigbeeDataCallback) -> DataObserver:
        """设置 ZigBee 数据监听。

        Args:
            callback: 数据回调。

        Returns:
            DataObserver。
        """
        ...

    def sendTCPIOTAddress(self, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 TCP IoT 地址。

        Args:
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendSetIOTaddress(self, oldAddress: int, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置 TCP IoT 地址。

        Args:
            oldAddress: 原地址。
            address: 新地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendTCPgetIOTVirtData(self, address: int, channel: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 TCP IoT 模拟量。

        Args:
            address: 地址。
            channel: 通道。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendTCPReadDI(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 TCP IoT DI。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendTCPSetDoVlue(self, address: int, channel: int, isOpen: Union[bool, int], callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置 TCP IoT DO。

        Args:
            address: 地址。
            channel: 通道。
            isOpen: 开关状态。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendRtuIotAddress(self, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 RTU IoT 地址。

        Args:
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendRtuSetIotAddress(self, oldAddress: int, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置 RTU IoT 地址。

        Args:
            oldAddress: 原地址。
            address: 新地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendRtugetIOTVirtData(self, address: int, channel: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 RTU IoT 模拟量。

        Args:
            address: 地址。
            channel: 通道。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendRtuWriteData(self, address: int, channel: int, isOpen: Union[bool, int], callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置 RTU IoT DO。

        Args:
            address: 地址。
            channel: 通道。
            isOpen: 开关状态。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendRtuReadDI(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 RTU IoT DI。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendGatewaySearch(self, apitag: str, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """查询网关设备。

        Args:
            apitag: 设备标识。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendGatewayControl(self, apitag: str, cmdid: Union[int, str], value: Any, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """控制网关设备。

        Args:
            apitag: 设备标识。
            cmdid: 指令 ID。
            value: 指令值。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendReadLedRed(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 RGB 红色值。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendReadLedGreen(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 RGB 绿色值。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def sendReadLedBlue(self, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """读取 RGB 蓝色值。

        Args:
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def controlRGBOne(self, channel: int, value: int, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置单路 RGB。

        Args:
            channel: 通道。
            value: 数值。
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def controlRGB(self, red: int, green: int, blue: int, address: int, callback: DataCallback, timeout: float = 0.5) -> DataObserver:
        """设置 RGB。

        Args:
            red: 红色值。
            green: 绿色值。
            blue: 蓝色值。
            address: 地址。
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...

    def getUWBData(self, callback: DataCallback, timeout: Optional[float] = None) -> DataObserver:
        """读取 UWB 数据。

        Args:
            callback: 数据回调。
            timeout: 超时时间。

        Returns:
            DataObserver。
        """
        ...
