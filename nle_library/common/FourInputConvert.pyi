from typing import Union

class FourInputConvert:
    @staticmethod
    def getCo2(value: Union[int, float]) -> float:
        """二氧化碳
        Args:
            value: 电流值
        Returns:
            值
        """
        ...
    @staticmethod
    def getHumidity(value: Union[int, float]) -> float:
        """湿度
        Args:
            value: 电流值
        Returns:
            值
        """
        ...
    @staticmethod
    def getLight(value: Union[int, float]) -> float:
        """光照
        Args:
            value: 电流值
        Returns:
            值
        """
        ...
    @staticmethod
    def getNoise(value: Union[int, float]) -> float:
        """噪音
        Args:
            value: 电流值
        Returns:
            值
        """
        ...
    @staticmethod
    def getSoilMoisture(value: Union[int, float]) -> float:
        """土壤水分
        Args:
            value: 电流值
        Returns:
            值
        """
        ...
    @staticmethod
    def getSoilTemperature(value: Union[int, float]) -> float:
        """土壤温度
        Args:
            value: 电流值
        Returns:
            值
        """
        ...
    @staticmethod
    def getTemperature(value: Union[int, float]) -> float:
        """温度
        Args:
            value: 电流值
        Returns:
            值
        """
        ...
    @staticmethod
    def getWaterLevel(value: Union[int, float]) -> float:
        """水位
        Args:
            value: 电流值
        Returns:
            值
        """
        ...
    @staticmethod
    def getWaterTemperature(value: Union[int, float]) -> float:
        """水温
        Args:
            value: 电流值
        Returns:
            值
        """
        ...

