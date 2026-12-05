"""调色板量化查找表（初始未实现，仅标准库）。"""


class PaletteMapper:
    """调色板量化查找表"""

    def __init__(self, palette, bits=4):
        """调色板与每通道量化位数"""
        raise NotImplementedError

    def map(self, rgb):
        """映射到最近调色板颜色"""
        raise NotImplementedError

    def map_many(self, pixels):
        """批量映射"""
        raise NotImplementedError

    def cache_size(self):
        """已建立的查找表项数"""
        raise NotImplementedError

    def palette_size(self):
        """调色板长度"""
        raise NotImplementedError
