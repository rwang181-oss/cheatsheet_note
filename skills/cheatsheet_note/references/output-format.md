# 输出与脚本使用

## 完整成品范本

[逐讲问答范本](../assets/lecture-notes.docx)展示了黄蓝题目底色、红色中文术语和深蓝色小问标签。每个标签紧接相应英文答案，题干中的多个小问可在同一段落中分别定位。[可运行的示例输入](../assets/example.json)给出了生成这种格式的 JSON。

## JSON 格式

UTF-8 JSON，包含 title 与 sections。每个 section 包含 heading 和非空 items 数组；每个 item 包含 priority（high/secondary）、question（中文问题，不含题号）、answer（单个连续英文段落）。题号由脚本自动生成。用 `[[中文术语]]` 标记红色粗体中文；英文和括号保持正常黑色。用 `【小问标签】` 标记深蓝色粗体行内标签（保留全角括号）。答案从一个标签开始，每个独立小问都有对应标签及非空答案；多个标签和答案保持同一行 JSON 字符串、同一 Word 段落。标签不能嵌套，不能和红色标记重叠。处理旧版无标签 JSON 时，先按各小问的语义补全标签再运行脚本。不要加入 HTML、Markdown 代码块或换行。题目、答案和模块标题都不能包含资料定位、课堂叙述、来源注释或证据说明。下方示例使用简化的课程知识，仅说明格式。

```json
{
  "title": "Sampling and Measurement",
  "sections": [
    {
      "heading": "Time and Frequency 时间与频率",
      "items": [
        {
          "priority": "high",
          "question": "采样间隔与采样频率有什么关系？",
          "answer": "【定义】The sampling interval ([[采样间隔]]) is the time between successive samples. 【换算】For equally spaced samples, a sampling frequency ([[采样频率]]) of 100 Hz gives an interval of 1/100 s, or 10 ms."
        }
      ]
    }
  ]
}
```

## 默认版式

| 元素 | 规格 |
|---|---|
| 页面 | A4，单栏，上下边距 1.25 cm，左右 1.35 cm |
| 英文/中文字体 | Arial / Noto Sans CJK SC（按实际可用字体调整） |
| 标题 | 14 pt，粗体 |
| 模块标题 | 11 pt，深蓝 `193B5B`，粗体 |
| 问题 | 10 pt，粗体，黄色 `FFF2A8` 或浅蓝 `D8E9FF` 底色 |
| 答案 | 10 pt，黑色，单倍行距，连续段落，段后 2 pt |
| 中文索引 | 同字号，红色 `C00000`，粗体，只标中文关键词 |
| 小问标签 | 同字号，深蓝色 `17365D`，粗体，保留 `【…】`，与英文答案同段，无底色 |

问题与答案尽量保持同页。若题目特别长或有用户页数上限，优先保留信息完整性与可读性，调整版面而不删概念。不要创建空白封面、页眉、页脚或大块彩色卡片。

## 调用

在 skill 根目录运行：

```bash
python scripts/render_cheatsheet.py assets/example.json example.docx
```

可选：`--font-size 9.5 --east-asian-font 'Noto Sans CJK SC' --no-legend`。依赖 `python-docx`（可通过 `python -m pip install python-docx` 安装，但只在允许安装的环境执行）。不需要网络、API key 或在线服务。脚本将检查 JSON 结构、空字段、无效颜色级别、换行、关键词标记及小问标签是否存在、格式完整且每个标签后有答案。标签语义与题干是否对应仍需人工核查。输出后使用环境提供的 DOCX 渲染器或 Word/LibreOffice 进行视觉检查。

## 纯知识点写法（必须遵守）

| 不合格 | 合格 |
|---|---|
| 某张幻灯片上的校准图讲了什么？ | 线性校准曲线的斜率和截距分别代表什么？ |
| As mentioned in the lecture, the readings had an offset. | Each reading exceeded its reference value by 0.4 V. |
| 相关计算方法在另一讲可以找到。 | For equally spaced samples, the sampling interval is Δt = 1/fₛ. A sampling frequency of 200 Hz gives an interval of 0.005 s. |

实际实验参数、技术条件、模型假设和科学限制可以保留，它们本身就是知识。删除的是“从哪找到”“谁讲过”“如何核对”之类的来源叙述，不是知识。将这些信息保留在内部检查表，最终笔记只保留可用于作答的内容。

脚本会拒绝一些明显的资料定位和课堂叙述措辞；它只能识别常见形式，仍必须人工语义检查，不得把通过脚本当成内容完整性或纯知识点的保证。

## 不合格样式

- 同一问题的不同小问无定位标签，或者按“定义：”“原理：”“用途：”每项拆成小段，浪费版面。正确做法是在同一段内用深蓝色粗体 `【定义】… 【原理】… 【用途】…`；根据题干具体内容灵活命名。
- 只写英文术语，没有中文索引；或者给所有普通英文词加翻译。
- 用三道题反复解释 PCA 最大方差，或把多种不相干算法压入一个超长段落。
- 在考试笔记中放入课堂行政安排、引用清单、证据边界、复习心得。
