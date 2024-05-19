class LedScreen:
    @staticmethod
    def clearLedScreenFrame(address: int) -> bytes:
        """清空LED屏(数据帧)
        Args:
            address: 设备地址
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def deleteWindow(address: int, winId: int) -> bytes:
        """删除窗体
        Args:
            address: 地址
            winId: 窗体ID
        """
        ...
    @staticmethod
    def setLedScreenTextFrame(address: int, x: int, y: int, textSize: int, textColor: int, txt: str) -> bytes:
        """设置显示文本(数据帧)
        Args:
            address: 设备地址
            x: x坐标
            y: y坐标
            textSize: 字号 （12~16）
            textColor: 颜色（0~1）
            txt: 文字内容
        Returns:
            数据帧
        """
        ...
    @staticmethod
    def setLedScreenWindowFrame(address: int, x: int, y: int, width: int, height: int, txt: str, clear: int, effect: int, speed: int, stay: int, textSize: int, textColor: int) -> bytes:
        """窗体文本(数据帧)
        Args:
            address: 地址
            x: x起始坐标
            y: y起始坐标
            width: 宽
            height: 高
            txt: 文本内容
            clear: 是否播放前清屏0不清 1清屏
            effect: 特效 5上移 6下移 7左移 8右移 (0~37)
            speed: 播放速度 0-7
            stay: 停留时间 秒
            textSize: 字体大小12 14 16
            textColor: 字体颜色0 黑 1 红
        Returns:
            数据帧
        """
        ...

