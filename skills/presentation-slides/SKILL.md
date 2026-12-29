---
name: presentation-slides
description: >-
  Builds group presentation slides from a specified PPTX template and font-size
  rules. Converts PPTX to a navigable HTML deck, maintains References.md in APA 7,
  makes a References page, drafts a group presentation Outline, makes Section
  pages, makes body pages from a slide plan, and merges HTML decks. Use when the
  user asks to make presentation slides, convert pptx to html, 制作references页,
  制作ref页, 制作组员 presentation Outline, 制作小章页, 制作正文页, 合并到html,
  or mentions presentation-slides.
---

# Presentation Slides

按指定模板和字体字号规范制作小组 presentation 幻灯片。当前已实现：PPTX 转 HTML、维护 `References.md`、制作 References 页、制作组员 presentation Outline、制作小章页、按内容安排制作正文页、把 HTML 页合并到底稿。其余功能等后续逐项补上。

库内脚本：

- `skills/presentation-slides/scripts/pptx_to_html.py`
- `skills/presentation-slides/scripts/make_references_page.py`
- `skills/presentation-slides/scripts/make_section_pages.py`
- `skills/presentation-slides/scripts/make_rq4_pages.py`
- `skills/presentation-slides/scripts/merge_html_decks.py`

制作 References 页、小章页和正文页时直接输出 HTML，不要把中间 pptx 当作产物。

调用时换成这些文件的绝对路径。

## 全局规则

1. 除了组员中文姓名和模板样式，其他必须全英文。这条覆盖 ppt、对话框里先给出的 Outline 表、确认后的 `Outline.md`，以及后续小章页和正文页。
2. 使用指定的模板 pptx 和字体字号规范。首次调用时检查工作目录下是否有这些规则文件；没有则生成。模板和规范也可能放在工作目录的 `template/` 里。
3. 该 skill 制作的 HTML 应像 PPT 一样支持全屏放映，并用 Esc 退出全屏。
4. 该 skill 制作的 HTML 默认支持这些翻页方式：点击左右的 Prev / Next；点击当前幻灯片页的左半部分上一页、右半部分下一页；鼠标滚轮上滚上一页、下滚下一页。后两条在全屏放映时也必须可用。

## 当前可用功能

### 把 PPTX 转成 HTML

用户要把某个 `.pptx` 转成 HTML，或要把转换后的页面插入到指定幻灯片时，先做转换。

1. 确认源文件是 `.pptx`，并确认输出路径。用户没给输出名时，默认写成与 PPTX 同目录、同主文件名的 `.html`。
2. 运行：

```bash
python "<SKILL_DIR>/scripts/pptx_to_html.py" "<input.pptx>" -o "<output.html>"
```

3. 脚本会调用本机 PowerPoint 按页导出，再写成单文件 HTML。图片以 base64 内嵌。默认翻页：Prev / Next、点击当前页左半/右半、滚轮上/下、方向键、空格、Home、End。F5 或 Present 进入全屏放映，Esc 退出全屏。全屏时半页点击和滚轮仍可翻页。
4. 在浏览器打开该 HTML，逐页核对：页数、模板页眉页脚、版式名称、占位文字是否与原 PPTX 一致。再核对：Prev / Next、半页点击、滚轮翻页；F5 或 Present 能进入全屏，全屏中半页点击和滚轮仍能翻页，Esc 能退出。`file://` 打不开时，在产物目录起本地 HTTP 服务再打开。
5. 交付时给出 HTML 路径、页数，以及实际用的源 PPTX。

用户还要求把转换后的页面合并到已有 HTML 底稿时，走下面的“合并 HTML 底稿”。

本机没有 PowerPoint 或 `pywin32` 时，停下来说明缺哪一项，不要改用会丢掉母版页眉页脚的简化导出。

### 制作 References 页

用户说“制作references页”“制作ref页”，或要求根据文献做 References 页时，走这一步。用户只要 References 页时，只输出这一页。

按下面顺序做，不要先手动画一页空白幻灯片。

1. 确认工作目录。测试时用 `test presentation-slides`。先找模板 pptx 和字体字号规范：工作目录根下没有，就到 `template/` 里找。两份都在才能继续；缺了再生成，不要跳过检查。
2. 读取字体字号规范，并打开模板里的 `References` 页，核对占位槽和实际字号。当前模板是：标题槽 `page-title-slot`，引用槽 `references-body-slot`；形状名后面可能带 ` Placeholder Carrier`。标题 36 pt 粗体红色，引用 12 pt Calibri。规范写引用用 12 pt，就按 12 pt，不要自行放大。
3. 收集引用。默认 APA 7。用户给了条目就用用户的条目，不编造文献。先写入工作目录的 `References.md`，再做页。期刊名连卷号、书名、数据集名、网页或 notebook 标题按 APA 7 加斜体，用 `*...*` 标在 `References.md` 里。
4. 用脚本按模板 `References` 版式直接生成这一页的 HTML。不要另外生成或交付中间 pptx：

```bash
python "<SKILL_DIR>/scripts/make_references_page.py" --template "<TemplateSlide.pptx>" --references "<References.md>" -o "<references.html>"
```

5. 测试时把 HTML 放到工作目录的 `Function Htmls/`。
6. 打开 HTML 核对：只有 1 页、标题是 References、用户给出的条目全部在、斜体还在、模板页眉页脚还在、Prev/Next、半页点击、滚轮翻页、全屏和 Esc 可用。

### 制作组员 presentation Outline

用户要制作组员 presentation Outline，或给出分工表时，走这一步。

1. 读取分工材料，整理每位组员负责的部分。不要把分工说明里的备课备注写进表格。
2. 先在对话框输出表格，等用户确认。确认前不要写 `Outline.md`。
3. 表格四列：`No.`、`Member`、`Section`、`Description`。只有 `Member` 用组员中文姓名；`Section` 和 `Description` 必须英文。用户说 description 先空着时，`Description` 留空。
4. 用户确认或改表后，按最终确认的内容把同一张表写入工作目录的 `Outline.md`。

### 制作小章页

用户要制作小章页时，走这一步。内容全部根据已确认的 `Outline.md` 填写。

1. 先确认工作目录里已有 `Outline.md`。没有就先做 Outline，不要从组员 pptx 反推小章内容。
2. 小章页四项：组员英文姓名、小章标号、小章标题、小章 description。标号用 `01`、`02` 这种两位数；标题用 Outline 的 `Section`；description 用 Outline 的 `Description`。用户说 desc 空着时，description 留空，不要保留模板占位词 `Chapter Desc`。
3. Outline 里只有中文姓名。小章页必须写英文名。英文名从用户材料或组内已有英文名读取，缺了就问，不要自行音译。
4. 打开模板 `Section` 页，核对四个槽：`chapter-kicker-slot` 英文名 28 pt，`chapter-num-slot` 标号 72 pt 粗体红，`chapter-title-slot` 标题 36 pt 粗体，`chapter-desc-slot` 说明 24 pt。形状名后面可能带 ` Placeholder Carrier`。
5. 用脚本按模板 `Section` 版式直接生成 HTML。不要另外生成或交付中间 pptx：

```bash
python "<SKILL_DIR>/scripts/make_section_pages.py" --template "<TemplateSlide.pptx>" --outline "<Outline.md>" --members "<Members.md>" -o "<section-pages.html>"
```

6. 测试时把 HTML 放到工作目录的 `Function Htmls/`。
7. 打开 HTML 核对：页数等于 Outline 行数、每页英文名/标号/标题与 Outline 对应、description 按用户要求留空或已填、模板页眉页脚还在、Prev/Next、半页点击、滚轮翻页、全屏和 Esc 可用。

### 制作正文页

用户给出 `ppt安排.md`、演讲稿安排，或直接在对话框写出页面安排时，走这一步。只做用户点名的那一部分正文页。

1. 先读内容安排，按其中的页序和“翻页”切开正文页。不要从组员旧 pptx 反推内容。小章页若用户没要，不要顺手做进去。
2. 正文从模板内容版式里选：对照用 `Contrast`，整页说明或图表用 `Open Brief`。标题 36 pt，正文优先 24 pt、不低于 20 pt，表格 18 pt、不低于 16 pt，页底提示词用 Source 的 12 pt。
3. 安排里写了图或表，就用工作目录或用户材料里的真实图和表。安排只说“放系数表”但没给出数字时，去组内报告或已有结果图里取，不要编造系数。
4. 变量表按安排要求排序。提示词放在每页底部 Source 位置。
5. 直接生成 HTML，不要另外生成或交付中间 pptx。测试时放到工作目录的 `Function Htmls/`。当前 RQ4 可用：

```bash
python "<SKILL_DIR>/scripts/make_rq4_pages.py" --template "<TemplateSlide.pptx>" --assets "<Infomations>" -o "<RQ4.html>"
```

6. 打开 HTML 逐页核对：页数、英文内容、图表是否完整、表格和底栏没有互相遮挡、提示词还在、Prev/Next、半页点击、滚轮翻页、全屏和 Esc 可用。

### 合并 HTML 底稿

用户要把某个 pptx 转成 HTML 并合并到已有 HTML 底稿，或要把小章页插到对应正文前面时，走这一步。

1. 先把源 pptx 转成 HTML。已有 HTML 底稿不要重做，只合并。
2. 小章页从已生成的 `section-pages.html` 按 Outline 序号取页。RQ3 是第 3 页，RQ4 是第 4 页。
3. 合并顺序按演讲顺序：小章页在该部分正文前面。例如 RQ3 小章 → RQ3 正文 → RQ4 小章 → RQ4 正文。
4. 运行：

```bash
python "<SKILL_DIR>/scripts/merge_html_decks.py" -o "<draft.html>" --part "<section-pages.html>:3" --part "<RQ3.html>" --part "<section-pages.html>:4" --part "<RQ4.html>"
```

5. 测试时把合并后的 HTML 放到工作目录的 `Function Htmls/`。
6. 打开合并稿核对：总页数等于各段页数之和、小章页和正文顺序正确、翻页/全屏/Esc 仍可用。
