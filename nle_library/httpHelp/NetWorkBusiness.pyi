from typing import Any, Callable, Optional, Union

from nle_library._types import NleResponse, SensorHistoryResponse, SensorRealtimeResponse

class NetWorkBusiness:
    def __init__(self, host: str, port: int) -> None:
        """云平台 HTTP 客户端

        Args:
            host: 主机地址
            port: 端口
        """
        ...

    def setAccessToken(self, accessToken: str) -> None:
        """设置访问令牌

        Args:
            accessToken: 访问令牌
        """
        ...

    def signIn(
        self,
        username: str,
        password: str,
        callback: Optional[Callable[..., Any]] = None,
    ) -> NleResponse: 
        """云平台登录请求

        Args:
            username: 账号
            password: 密码
            callback: 回调函数

        Returns:
            NleResponse
        """
        ...

    def getSensor(self, deviceId: Union[int, str], apiTag: str) -> NleResponse:
        """获取单个传感器实时数据

        Args:
            deviceId: 设备 ID
            apiTag: 传感器标识

        Returns:
            NleResponse
        """
        ...

    def getSensorsRealTimeData(
        self,
        projectId: Union[int, str],
        deviceId: Union[int, str] = 0,
    ) -> SensorRealtimeResponse:
        """获取设备当前所有数据

        Args:
            projectId: 项目 ID
            deviceId: 设备 ID

        Returns:
            SensorRealtimeResponse

        示例:
            result = client.getSensorsRealTimeData(1001, deviceId=2001)
        """
        ...

    def getDeviceSensorHistoryDatas(self, deviceId: Union[int, str], apiTag: str) -> SensorHistoryResponse:
        """获取设备历史数据

        Args:
            deviceId: 设备 ID
            apiTag: 传感器标识

        Returns:
            SensorHistoryResponse
        """
        ...

    def control(self, deviceId: Union[int, str], apiTag: str, data: Any) -> NleResponse:
        """发送控制指令

        Args:
            deviceId: 设备 ID
            apiTag: 控制标识
            data: 指令数据

        Returns:
            NleResponse
        """
        ...
