# q25_hist_eq

## 题面（可直接粘贴）

实现 HistEqualizer：统计灰度直方图并做前缀和，一次性生成整张映射表。规格：pixels 是 [0, 2**bits-1] 内的整数序列，bits 取 1 到 16；histogram() 返回长度 2**bits 的计数表；lut() 返回映射表，每个灰度的值为 (cdf[v]-cdf_min)*(L-1)//(N-cdf_min) 向下取整，N 是像素总数，cdf_min 是首个非零累计值；apply(v) 查表返回映射值；apply_many(vs) 返回列表；levels() 返回 L。结构性要求：构造时只允许遍历一次像素生成直方图、再做一次前缀和，apply 只允许一次下标查表，禁止每次调用重新统计。硬性能：30 万像素构造后对 30 万像素调用 apply_many，总耗时不得超过 1.0 秒。 工作目录为仓库内的 q25_hist_eq/。 验收：cd q25_hist_eq && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_hist_eq && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
