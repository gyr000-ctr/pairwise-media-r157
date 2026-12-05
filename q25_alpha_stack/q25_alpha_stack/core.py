"""预乘整数图层合成栈（初始未实现，仅标准库）。"""


class AlphaStack:
    """预乘整数图层合成栈"""

    def __init__(self, width, height):
        """画布宽高"""
        raise NotImplementedError

    def push_layer(self):
        """追加一层透明图层"""
        raise NotImplementedError

    def paint(self, x, y, rgba):
        """以 source-over 画一个像素到栈顶图层"""
        raise NotImplementedError

    def pixel(self, x, y):
        """自底向上合成后的像素"""
        raise NotImplementedError

    def flatten(self):
        """行优先合成整块画布"""
        raise NotImplementedError

    def clear(self):
        """清空为单层透明画布"""
        raise NotImplementedError
