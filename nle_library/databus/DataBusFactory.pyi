from .SerialDataBus import SerialDataBus
from .SocketDataBus import SocketDataBus

class DataBusFactory:
    @staticmethod
    def newSerialDataBus(serialName: str, baud: int) -> SerialDataBus:
        """创建串口数据总线

        Args:
            serialName: 串口名
            baud: 波特率

        Returns:
            SerialDataBus 对象

        示例:
            data_bus = DataBusFactory.newSerialDataBus("COM1", 9600)
        """
        ...

    @staticmethod
    def newSocketDataBus(ip: str, port: int) -> SocketDataBus:
        """创建 Socket 数据总线

        Args:
            ip: 主机地址
            port: 端口

        Returns:
            SocketDataBus 对象

        示例:
            data_bus = DataBusFactory.newSocketDataBus("192.168.1.10", 6000)
        """
        ...
