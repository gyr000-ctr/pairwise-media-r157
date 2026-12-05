"""直方图均衡映射表（初始未实现，仅标准库）。"""


class HistEqualizer:
    """直方图均衡映射表"""

    def __init__(self, pixels, bits=8):
        """像素序列与位深"""
        raise NotImplementedError

    def histogram(self):
        """长度 2**bits 的计数表"""
        raise NotImplementedError

    def lut(self):
        """长度 2**bits 的映射表"""
        raise NotImplementedError

    def apply(self, value):
        """查表映射单个像素"""
        raise NotImplementedError

    def apply_many(self, values):
        """批量查表映射"""
        raise NotImplementedError

    def levels(self):
        """灰度级数 2**bits"""
        raise NotImplementedError
