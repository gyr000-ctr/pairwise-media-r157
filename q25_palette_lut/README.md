# q25_palette_lut

## 题面（可直接粘贴）

实现 PaletteMapper：给调色板配一层量化颜色查找表，把任意 RGB 吸附到最近色。规格：palette 是非空的 (r, g, b) 整数列表，分量取 0 到 255；bits 取 1 到 8，按每通道保留 bits 位量化成查找键；map(rgb) 返回调色板中欧氏距离最近的 (r, g, b)，距离相同取下标最小者；map_many(pixels) 返回列表；cache_size() 返回已建立的查找表项数；palette_size() 返回调色板长度。结构性要求：最近色必须按量化键缓存在字典里，同一键只计算一次，命中键时不得再扫描调色板。硬性能：64 色调色板、bits 为 5 时执行 30 万次 map，总耗时不得超过 1.0 秒。 工作目录为仓库内的 q25_palette_lut/。 验收：cd q25_palette_lut && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_palette_lut && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
