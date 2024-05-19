from typing import Any, Union

class CenterGateway:
    @staticmethod
    def GatewaySearch(apitag: str) -> bytes:
        """查询设备
        Args:
            apiTag: 传感器标识
        Returns:
            查询协议
        """
        ...
    @staticmethod
    def GatewayControl(apitag: str, cmdid: Union[int, str], value: Any) -> bytes:
        """命令控制
        Args:
            apiTag: 执行器标识
            cmdID: 控制ID
            value: 值
        Returns:
            控制协议
        """
        ...

