# q25_box_blur

## 题面（可直接粘贴）

实现 BoxBlur：借助积分图把二维均值模糊降到每像素常数时间。规格：width 与 height 是正整数，data 是按行优先排布的 width*height 个有限数；integral() 返回 (height+1)×(width+1) 的积分图且 integral()[0][0] 为 0；rect_sum(x0, y0, x1, y1) 以闭区间返回矩形和；mean(x, y, radius) 返回以 (x, y) 为中心、被画布边界裁剪后的窗口平均值，除数是窗口内真实像素数；blur(radius) 返回行优先的平均值列表。结构性要求：窗口和必须由积分图四次取值相减得到，mean 与 blur 都不得对窗口内像素逐个累加。硬性能：300×300 图上连续 3 次 blur(5) 加 3000 次 mean，总耗时不得超过 1.5 秒。 工作目录为仓库内的 q25_box_blur/。 验收：cd q25_box_blur && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_box_blur && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
