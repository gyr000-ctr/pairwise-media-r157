# q25_scanline_fill

## 题面（可直接粘贴）

实现 ScanlineFiller：用行跨度栈在带墙网格里做四连通泛洪填充。规格：width 与 height 是正整数，walls 是不可通行的格点列表；fill(x, y) 把与 (x, y) 四连通的空格全部标记为已填并返回本次填充数量，起点落在墙上返回 0，起点越界抛 ValueError；is_filled(x, y) 返回该格是否已填；filled_count() 返回全网格已填格数；last_spans() 返回上一次 fill 处理的行跨度数；reset() 清空全部填充。结构性要求：必须用行跨度栈，每次把一行左右延展成一整段并整段标记，再只向相邻行压入新种子，跨度计数等于处理过的行段数，禁止逐格入栈，也禁止每次 fill 全画布扫描。硬性能：800×800 网格用竖墙切成 8 列宽的条带，连续填满 30 个条带，总耗时不得超过 1.0 秒。 工作目录为仓库内的 q25_scanline_fill/。 验收：cd q25_scanline_fill && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_scanline_fill && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
