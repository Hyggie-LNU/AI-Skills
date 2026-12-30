# Lingnan University Template Design Specification

岭南大学小组汇报 HTML 页复用本规格。画布 16:9。页上文字用英文。页眉左侧是官方双语校名图，右上角是校训。底栏为岭南红，没有页码。

选用哪一版式，仍受 `learnings/aesthetic-ability.md` 约束。版式库提供结构，不自动等于可上页。

## I. Template Overview

| 项目 | 定义 |
|---|---|
| 用途 | 岭南大学课程小组汇报 |
| 放映 | 现场口头汇报。页上给结构、对照、关键词、必要证据和短出处 |
| 版式角色 | Cover、Session Plan、Section、Open Brief、Numbered Points、Contrast、Three Columns、Four Steps、Comparison Table、Three Metrics、Figure and Notes、Four Tiles、SWOT、Judgment、References、Close |

页眉页脚固定。其余文字是占位。

## II. Color Scheme

| Role | Color | Application |
|---|---|---|
| Lingnan red | #E31E27 | Top rule, footer, section number, metric figures, short rules, reference title |
| Ink | #181818 | Titles and body text |
| Wordmark gray | #75797C | Subtitles, agenda times, secondary notes |
| Silver | #BCBDC1 | Column, table, and quadrant hairlines |
| Red wash | #E31E27 at 8% opacity | Judgment field. Cover, section, and close arcs use the same red at 10% opacity |
| White | #FFFFFF | Page ground and footer wordmark |

## III. Typography

全篇只用 Calibri。字号是 PowerPoint 点数。本画布 1280×720 上，1 px 等于 0.75 pt。细表见 [字体字号规范.md](字体字号规范.md)。

| Role | Size | Weight | Use |
|---|---|---|---|
| Cover and closing title | 48 pt | Bold | At most two lines |
| Slide title | 36 pt | Bold | One line preferred, two at most |
| Subtitle and column heading | 28 pt | Regular or bold | Agenda items, column titles, step labels, quadrant titles |
| Body | 24 pt | Regular | Argument text. Do not set body below 20 pt |
| Table header | 20 pt | Bold | Comparison-table column titles |
| Table text | 18 pt | Regular | Comparison-table cells. Floor 16 pt |
| Large figure | 72 pt on the section opener; 64 pt when three figures share a page | Bold | One to three figures on a page. Floor 48 pt |
| Citation | 12 pt | Regular | Reference list and the source line. Floor 10 pt. Not for the argument |

## IV. Signature Design Elements

- One master: white ground, a 6 px red rule at the top edge, the bilingual signature at x=48 y=16 (210×65), the motto at x=1010 y=16 (222×59.6), a 40 px red footer, the emblem, and the white wordmark LINGNAN UNIVERSITY at 12 pt.
- The signature, motto, emblem, rules, arcs, spines, and wash are fixed. Every other word is a placeholder.
- A red arc sits low on the cover's left and on the right of the section opener and the close.
- The agenda time column is right-aligned. Every other text slot is left-aligned and starts at the upper left of its frame.
- Content pages place a 56×4 red rule under the title band. The reference title uses the same band in red, and its body is set at citation size.
- The comparison table is an open grid. SWOT is one field cut by a silver cross. Four tiles are separated by gaps and a short red tick, not by cards.

Canvas: 1280×720. Viewbox: `0 0 1280 720`.

## V. Page Roster

| File | Layout key | Picker name | Role | Slots |
|---|---|---|---|---|
| `layouts/01_cover.svg` | cover | Cover | Opening title, subtitle, presenters, and date. | `{{TITLE}}`, `{{SUBTITLE}}`, `{{AUTHOR}}`, `{{DATE}}` |
| `layouts/02_toc.svg` | agenda | Session Plan | Six editable agenda rows with a right-aligned time mark. | `{{PAGE_TITLE}}`, `{{TOC_ITEM_1_TITLE}}`, `{{TOC_ITEM_1_DESC}}`, `{{TOC_ITEM_2_TITLE}}`, `{{TOC_ITEM_2_DESC}}`, `{{TOC_ITEM_3_TITLE}}`, `{{TOC_ITEM_3_DESC}}`, `{{TOC_ITEM_4_TITLE}}`, `{{TOC_ITEM_4_DESC}}`, `{{TOC_ITEM_5_TITLE}}`, `{{TOC_ITEM_5_DESC}}`, `{{TOC_ITEM_6_TITLE}}`, `{{TOC_ITEM_6_DESC}}` |
| `layouts/03_chapter.svg` | chapter | Section | Section opener used once at the start of each speaker. | `{{SECTION_NAME}}`, `{{CHAPTER_NUM}}`, `{{CHAPTER_TITLE}}`, `{{CHAPTER_DESC}}` |
| `layouts/04a_content_brief.svg` | brief | Open Brief | Title plus one open text field. | `{{PAGE_TITLE}}`, `{{CONTENT_AREA}}`, `{{SOURCE}}` |
| `layouts/04b_content_points.svg` | points | Numbered Points | Four stacked points. The number is part of the editable line. | `{{PAGE_TITLE}}`, `{{POINT_1}}`, `{{POINT_2}}`, `{{POINT_3}}`, `{{POINT_4}}`, `{{SOURCE}}` |
| `layouts/04c_content_contrast.svg` | contrast | Contrast | Two columns with editable headings. | `{{PAGE_TITLE}}`, `{{LEFT_TITLE}}`, `{{LEFT_CONTENT}}`, `{{RIGHT_TITLE}}`, `{{RIGHT_CONTENT}}`, `{{SOURCE}}` |
| `layouts/04d_content_three.svg` | three | Three Columns | Three equal columns with editable headings. | `{{PAGE_TITLE}}`, `{{COLUMN_1_TITLE}}`, `{{COLUMN_1}}`, `{{COLUMN_2_TITLE}}`, `{{COLUMN_2}}`, `{{COLUMN_3_TITLE}}`, `{{COLUMN_3}}`, `{{SOURCE}}` |
| `layouts/04e_content_steps.svg` | steps | Four Steps | Four sequential bands, each with a heading and a note. | `{{PAGE_TITLE}}`, `{{STEP_1_TITLE}}`, `{{STEP_1}}`, `{{STEP_2_TITLE}}`, `{{STEP_2}}`, `{{STEP_3_TITLE}}`, `{{STEP_3}}`, `{{STEP_4_TITLE}}`, `{{STEP_4}}`, `{{SOURCE}}` |
| `layouts/04f_content_table.svg` | compare | Comparison Table | A header row and four comparison rows. Every cell is editable. | `{{PAGE_TITLE}}`, `{{DIMENSION}}`, `{{CASE_A}}`, `{{CASE_B}}`, `{{ROW_1}}`, `{{A_1}}`, `{{B_1}}`, `{{ROW_2}}`, `{{A_2}}`, `{{B_2}}`, `{{ROW_3}}`, `{{A_3}}`, `{{B_3}}`, `{{ROW_4}}`, `{{A_4}}`, `{{B_4}}`, `{{SOURCE}}` |
| `layouts/04g_content_metrics.svg` | metrics | Three Metrics | Three large figures, one caption each. | `{{PAGE_TITLE}}`, `{{METRIC_1}}`, `{{METRIC_1_LABEL}}`, `{{METRIC_2}}`, `{{METRIC_2_LABEL}}`, `{{METRIC_3}}`, `{{METRIC_3_LABEL}}`, `{{SOURCE}}` |
| `layouts/04h_content_figure.svg` | figure | Figure and Notes | A replaceable picture beside an editable note. | `{{PAGE_TITLE}}`, `{{CONTENT_AREA}}`, `{{SOURCE}}` |
| `layouts/04i_content_tiles.svg` | tiles | Four Tiles | Four equal fields with editable headings. | `{{PAGE_TITLE}}`, `{{TILE_1_TITLE}}`, `{{TILE_1}}`, `{{TILE_2_TITLE}}`, `{{TILE_2}}`, `{{TILE_3_TITLE}}`, `{{TILE_3}}`, `{{TILE_4_TITLE}}`, `{{TILE_4}}`, `{{SOURCE}}` |
| `layouts/04j_content_swot.svg` | swot | SWOT | One field divided into four editable quadrants. | `{{PAGE_TITLE}}`, `{{STRENGTHS}}`, `{{STRENGTHS_NOTES}}`, `{{WEAKNESSES}}`, `{{WEAKNESSES_NOTES}}`, `{{OPPORTUNITIES}}`, `{{OPPORTUNITIES_NOTES}}`, `{{THREATS}}`, `{{THREATS_NOTES}}`, `{{SOURCE}}` |
| `layouts/04k_content_judgment.svg` | judgment | Judgment | A short recap above one emphasized conclusion. | `{{PAGE_TITLE}}`, `{{CONTENT_AREA}}`, `{{KEY_MESSAGE}}`, `{{SOURCE}}` |
| `layouts/04l_content_references.svg` | references | References | Reference title and one empty citation field at citation size. | `{{PAGE_TITLE}}`, `{{CONTENT_AREA}}` |
| `layouts/05_ending.svg` | close | Close | Thank-you line, subtitle, and contact line. | `{{THANK_YOU}}`, `{{ENDING_SUBTITLE}}`, `{{CONTACT_INFO}}` |

Section 是每位讲者开头的小章页。其后正文从内容版式里选用。

## VI. Assets

| File | Use |
|---|---|
| `images/LU_StdSignature_FullColour.jpg` | Header signature on every page |
| `images/Tagline.png` | Header motto on every page |
| `images/Lingnan_Emblem.jpg` | Footer emblem |
| `images/figure_placeholder.png` | Empty picture well on the figure layout |
| `preview/LU-TemplateSlides.pptx` | 版式对照原件 |

SVG 里的图片路径是 `../images/...`。

## VII. Placeholder Overrides

Agenda rows use the indexed TOC names. Comparison cells, metrics, steps, tiles, and SWOT quadrants use their own names because they are repeated fields rather than one shared content area.
