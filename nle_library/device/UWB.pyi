from typing import List, Union

from nle_library.common.UWBData import UWBData

class UWB:
    @staticmethod
    def decodeUWBData(data: Union[bytes, bytearray, List[int]]) -> UWBData:
        """UWB数据解码
        Args:
            data: 数据
        Returns:
            x,y,z值
        """
        ...

