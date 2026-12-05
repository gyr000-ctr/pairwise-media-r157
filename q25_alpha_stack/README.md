# q25_alpha_stack

## 题面（可直接粘贴）

实现 AlphaStack：以预乘整数维护图层栈，自底向上合成半透明像素。规格：width 与 height 是正整数；push_layer() 追加一层透明图层；paint(x, y, rgba) 把 8 位 (r, g, b, a) 以 source-over 画到栈顶图层；pixel(x, y) 返回该点自底向上合成的 (r, g, b, a)；flatten() 返回行优先的整块合成结果；clear() 把画布恢复成单层全透明。结构性要求：图层内容必须存成预乘 alpha 的整数 (r*a, g*a, b*a, a)，source-over 用 out = src + dst*(255-sa)//255 计算，paint 只允许写单个像素，禁止每次绘制重建整块画布。硬性能：200×200 画布上连续 10 万次 paint 加一次 flatten，总耗时不得超过 1.0 秒。 工作目录为仓库内的 q25_alpha_stack/。 验收：cd q25_alpha_stack && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_alpha_stack && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：图形渲染
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
