from typing import Sequence

Vector3 = Sequence[float]

class Trilateration:
    def __init__(self) -> None:
        """Initialize self. See help(type(self)) for accurate signature."""
        ...
    def GetLocation(self, anchorArrays: Sequence[Vector3], Range_deca: Sequence[float]) -> Vector3:
        """GetLocation
        Args:
            anchorArrays: anchorArrays
            Range_deca: Range_deca
        Returns:
            值
        """
        ...
    def cross(self, vector1: Vector3, vector2: Vector3) -> Vector3:
        """交叉
        Args:
            vector1: 参数1
            vector2: 参数2
        Returns:
            位
        """
        ...
    def dot(self, vector1: Vector3, vector2: Vector3) -> float:
        """点
        Args:
            vector1: 参数1
            vector2: 参数2
        Returns:
            值
        """
        ...
    def vdiff(self, vector1: Vector3, vector2: Vector3) -> Vector3:
        """相减
        Args:
            vector1: 参数1
            vector2: 参数2
        Returns:
            值
        """
        ...
    def vdist(self, vector1: Vector3, vector2: Vector3) -> float:
        """距离
        Args:
            vector1: 参数1
            vector2: 参数2
        Returns:
            值
        """
        ...
    def vdiv(self, vector: Vector3, n: float) -> Vector3:
        """除以N
        Args:
            vector: 参数
            n: N
        Returns:
            值
        """
        ...
    def vmul(self, vector: Vector3, n: float) -> Vector3:
        """乘以N
        Args:
            vector: 参数
            n: N
        Returns:
            值
        """
        ...
    def vnorm(self, vector: Vector3) -> Vector3:
        """标准
        Args:
            vector: 参数
        Returns:
            位
        """
        ...
    def vsum(self, vector1: Vector3, vector2: Vector3) -> Vector3:
        """相加
        Args:
            vector1: 参数1
            vector2: 参数2
        Returns:
            值
        """
        ...
    def gdoprate(self, tag: Vector3, p1: Vector3, p2: Vector3, p3: Vector3) -> float:
        """gdoprate
        Args:
            tag: tag
            p1: p1
            p2: p2
            p3: p3
        Returns:
            值
        """
        ...
    def sphereline(self, p1: Vector3, p2: Vector3, sc: Vector3, r: float) -> Vector3:
        """sphereline
        Args:
            p1: p1
            p2: p2
            sc: sc
            r: r
        Returns:
            值
        """
        ...
    def trilateration(self, p1: Vector3, r1: float, p2: Vector3, r2: float, p3: Vector3, r3: float, p4: Vector3, r4: float, maxzero: float) -> Vector3:
        """trilateration
        Args:
            p1: p1
            r1: r1
            p2: p2
            r2: r2
            p3: p3
            r3: r3
            p4: p4
            r4: r4
            maxzero: maxzero
        Returns:
            值
        """
        ...
    def deca_3dlocate(self, p1: Vector3, r1: float, p2: Vector3, r2: float, p3: Vector3, r3: float, p4: Vector3, r4: float) -> Vector3:
        """deca_3dlocate
        Args:
            p1: p1
            r1: r1
            p2: p2
            r2: r2
            p3: p3
            r3: r3
            p4: p4
            r4: r4
        Returns:
            值
        """
        ...

