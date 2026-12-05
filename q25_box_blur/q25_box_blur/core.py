"""积分图均值模糊（初始未实现，仅标准库）。"""


class BoxBlur:
    """积分图均值模糊"""

    def __init__(self, width, height, data):
        """行优先像素、宽高"""
        raise NotImplementedError

    def integral(self):
        """二维积分图"""
        raise NotImplementedError

    def rect_sum(self, x0, y0, x1, y1):
        """闭区间矩形和"""
        raise NotImplementedError

    def mean(self, x, y, radius):
        """以点为中心、裁剪后的窗口均值"""
        raise NotImplementedError

    def blur(self, radius):
        """全图均值模糊结果"""
        raise NotImplementedError
