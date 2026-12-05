"""行跨度栈泛洪填充（初始未实现，仅标准库）。"""


class ScanlineFiller:
    """行跨度栈泛洪填充"""

    def __init__(self, width, height, walls=None):
        """网格尺寸与墙点列表"""
        raise NotImplementedError

    def fill(self, x, y):
        """从起点填充四连通区域，返回本次填充数"""
        raise NotImplementedError

    def is_filled(self, x, y):
        """该格是否已填"""
        raise NotImplementedError

    def filled_count(self):
        """全网格已填格数"""
        raise NotImplementedError

    def last_spans(self):
        """上一次 fill 处理的行跨度数"""
        raise NotImplementedError

    def reset(self):
        """清空全部填充"""
        raise NotImplementedError
